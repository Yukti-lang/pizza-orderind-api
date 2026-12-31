from fastapi import APIRouter, Depends ,HTTPException
from schema_pydantic import Pizza,Order, Order_response, Update_Model, Update_StatusModel
from fastapi_jwt_auth import AuthJWT
from sqlalchemy.orm import Session
from database_conn import get_db
from models import User,Orders
from fastapi.encoders import jsonable_encoder


order_route = APIRouter(
    prefix = "/orders",
    tags = ["orders"] 
)

@order_route.get("/")
def get_orders(Authorise: AuthJWT=Depends()):
    """
        ## This is a sample page 

    """
    try:
        Authorise.jwt_required()
    except Exception as e:
        raise HTTPException(status_code = 400, detail="Invalid user")
    return {"message": "List of orders"}

#query parameter
# @order_route.get("/pizza")
# def get_pizzas(category: str = None):
#     if category:
#         return {
#             "category": category,
#             "pizza": [p for p in pizzas if p.category == category]
#         }
#     return {"pizzas": "Pizzas not found"}

#path parameter
# @order_route.get("/pizza/{pid}")
# def getbbyid(pid: int):
#     for p in pizzas:
#         if p.id == pid:
#             return p
#     raise HTTPException(status_code=404, detail="Pizza not found")

@order_route.post("/order")
def create_order(p: Order,Authorise:AuthJWT = Depends(), db:Session = Depends(get_db)):
    """
        ## This is a page to place order
        it requires:
        - qty:integer
        - flavour:string
        - pizza-size:string
    """
    try:
        Authorise.jwt_required()
    except Exception as e:
        raise HTTPException(status_code = 400, detail="Invalid token")

    current_user = Authorise.get_jwt_subject()
    user = db.query(User).filter(current_user==User.username).first()
    if not user:
        raise HTTPException(status_code = 400, detail="user not found")

    norder = Orders(
        qty = p.qty,
        flavour = p.flavour,
        pizza_size = p.pizza_size,
        user_id = user.id
    )
    db.add(norder)
    db.commit()
    db.refresh(norder)
    return norder

# get all pizzas as admin
@order_route.get("/orders")
def get_pizzas(Authorise:AuthJWT = Depends(), db:Session = Depends(get_db)):
    """
    ## This is a page to access all orders as admin

    """
    try:
        Authorise.jwt_required()
    except Exception as e:
        raise HTTPException(status_code = 400, detail = "Invalid token")

    current_user = Authorise.get_jwt_subject()

    user = db.query(User).filter(current_user == User.username).first()
    if user.is_staff:
        all_orders = db.query(Orders).all()
        return all_orders
    raise HTTPException(status_code = 400, detail = "You are not an admin")

#get order by id
@order_route.get("/order/{oid}")
def get_byid(oid:int, authorise:AuthJWT = Depends(), db:Session = Depends(get_db)):
    """
    ## Get access to order by order id by admin
    reuires - 
    - order id:integer

    """
    try:
        authorise.jwt_required()
    except Exception as e:
        raise HTTPException(status_code = 401, detail = "Invalid token")

    current_user = authorise.get_jwt_subject()
    user = db.query(User).filter(current_user == User.username).first()
    if user.is_staff:
        order = db.query(Orders).filter(Orders.id == oid).first()
        return order
    raise HTTPException(status_code = 401, detail = "You are not allowed to carry this operation !")

#get current user order
@order_route.get("/user/orders")
def getcurrentuser(authorise:AuthJWT = Depends(), db:Session = Depends(get_db)):
    """
    ## Page to get particular user order like if i login i would get access to see all my order

    """
    try:
        authorise.jwt_required()
    except Exception as e:
        raise HTTPException(status_code = 401, detail = "Invalid token")
    current_user = authorise.get_jwt_subject()
    user = db.query(User).filter(User.username == current_user).first()
    if not user:
        raise HTTPException(status_code = 401, detail = "User not found !")
    return user.orders

#get current user specific order
@order_route.get("/user/order/{order_id}")
def getspecificorder(order_id:int, authorise:AuthJWT = Depends(), db:Session = Depends(get_db)):
    """
    ## page to access a particular order of a user like if i login i can access any particular order throught order id.

    """
    try:
        authorise.jwt_required()
    except Exception as e:
            raise HTTPException(status_code = 401, detail = "Invalid token")

    current_user = authorise.get_jwt_subject()
    user = db.query(User).filter(User.username == current_user).first()
    order = user.orders
    for o in order:
        if o.id == order_id:
            return o
    raise HTTPException(status_code = 401, detail = "No order with such id")

#update an order
@order_route.put("/order/update/{order_id}")
def update_order(order_id:int, update_data:Update_Model, authorise:AuthJWT = Depends(), db:Session = Depends(get_db)):
    """
    ## page to update an order of logined user
    ## requires :
    - qty : integer-optional
    - flavour : string-optional
    - pizza size : string-optional

    """
    try:
        authorise.jwt_required()
    except Exception as e:
        raise HTTPException(status_code = 401, detail = "Invalid token")

    current_user = authorise.get_jwt_subject()
    user = db.query(User).filter(User.username == current_user).first()
    if not user:
        raise HTTPException(status_code = 401, detail = "User not found")
    
    order = db.query(Orders).filter(Orders.id == order_id, Orders.user_id == user.id).first()
    if not order:
        raise HTTPException(status_code = 401, detail = "No order with such id")
    if order:
        if update_data.qty:
            if update_data.qty<=0:
                raise HTTPException(status_code = 401, detail = "Quantity must be non zero")
            order.qty = update_data.qty

        if update_data.flavour:
            order.flavour = update_data.flavour

        if update_data.pizza_size:
            valid_size = ["SMALL" , "LARGE" , "MEDIUM" , "EXTRA-LARGE"]
            if update_data.pizza_size not in valid_size:
                raise HTTPException(status_code = 401, detail = "Invalid pizza size")
            order.pizza_size = update_data.pizza_size
    db.commit()
    db.refresh(order)
    return {
        "Message" : "Ordered updated successfully",
        "Updates order":order
    }

#update status
@order_route.put("/order/status/{order_id}")
def update_status(order_id:int, update_status: Update_StatusModel ,authorise: AuthJWT = Depends(), db:Session = Depends(get_db)):
    """
    ## page to update status only admin can access
    ## requires :
    - status : string-optional
    """
    try:
        authorise.jwt_required()
    except Exception as e:
        raise HTTPException(status_code = 401, detail = "Invalid token")

    subject = authorise.get_jwt_subject()
    user = db.query(User).filter(User.username == subject).first()
    if not user:
        raise HTTPException(status_code = 401, detail = "User not found")
    order = db.query(Orders).filter(Orders.id == order_id).first()
    if not order:
        raise HTTPException(status_code = 401, detail = "No order with such id")

    if user.is_staff:
        if update_status.status:
            valid = ["PENDING" , "IN-TRANSIT" , "DELIVERED"]
            if update_status.status not in valid:
                raise HTTPException(status_code = 401, detail = "Invalid choice")
            order.status = update_status.status

    db.commit()
    db.refresh(order)
    return {
        "Message":"Status updatees successfully",
        "Updated status":order.status
    }

#delete order
@order_route.delete("/order/delete/{order_id}")
def delete_order(order_id:int, authorise:AuthJWT = Depends(), db:Session = Depends(get_db)):
    """
    ## Page to delete order all users can access
    ## requires :
    - order id : integer
    """
    try:
        authorise.jwt_required()
    except Exception as e:
        raise HTTPException(status_code = 401, detail = "Invalid token")
    current_user = authorise.get_jwt_subject()
    user = db.query(User).filter(User.username == current_user).first()
    if not user:
        raise HTTPException(status_code = 401, detail = "User not found")
    order = db.query(Orders).filter(Orders.id == order_id).first()
    if order:
        db.delete(order)
        db.commit()
        return{
            "Message" : "Order deleted"
        }
    if not order:
        raise HTTPException(status_code = 401, detail = "User not found")
   
