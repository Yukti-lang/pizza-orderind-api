from fastapi import APIRouter, HTTPException, Depends
from schema_pydantic import SignUser
from sqlalchemy.orm import Session
from database_conn import SessionLocal, engine, get_db
from models import User as UserModel
from werkzeug.security import generate_password_hash, check_password_hash
from fastapi import status
from schema_pydantic import LoginUser
from fastapi_jwt_auth import AuthJWT
from fastapi.encoders import jsonable_encoder

auth_route = APIRouter(
    prefix = "/auth",
    tags = ["auth"]
)

# ses = SessionLocal(bind = engine)

@auth_route.get("/")
def get_auth(Authorise:AuthJWT = Depends()):

    try:
        Authorise.jwt_required()
        cuser = Authorise.get_jwt_subject()
        return {
            "message": "Authentication route",
            "c_user":cuser
            }
    except Exception as e:
        raise HTTPException(status_code = 401, detail="Invalid Token")
    

@auth_route.post("/signup", response_model=SignUser, status_code=status.HTTP_201_CREATED)
def signup(user: SignUser, db: Session = Depends(get_db)):
    """
    ## Page to signup a new user it reuires : 
        username:str
        email:str
        password:str
    """
    db_mail = db.query(UserModel).filter(UserModel.email == user.email).first()
    if db_mail:
        raise HTTPException(status_code=400, detail="Email already exists")

    db_name = db.query(UserModel).filter(UserModel.username == user.username).first()
    if db_name:
        raise HTTPException(status_code=400, detail="Username already exists")

    new_user = UserModel(
        username = user.username,
        email = user.email,
        password = generate_password_hash(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

#login
@auth_route.post("/login",status_code = 200)
def login(user: LoginUser, authorise:AuthJWT = Depends(), db: Session = Depends(get_db)):
    """
    ## Page to login, it requires:
        username:str
        password:str
    and returns a token pair 'access' and 'refresh'
    """
    db_user = db.query(UserModel).filter(UserModel.username == user.username).first()
    if db_user and check_password_hash(db_user.password, user.password):
        access_token = authorise.create_access_token(subject=db_user.username)
        refresh_token = authorise.create_refresh_token(subject=db_user.username)

        res = {
            "access": access_token,
            "refresh": refresh_token
        }
        return jsonable_encoder(res)
    raise HTTPException(status_code=400, detail="Invalid user")

#refresh tokens
@auth_route.post("/refresh")
def newaccess(Authorise: AuthJWT = Depends()):
    try:
        Authorise.jwt_refresh_token_required()
        cuser = Authorise.get_jwt_subject()
        newaccesst = Authorise.create_access_token(subject = cuser)
    except Exception as e:
        raise HTTPException(status_code = 400, detail = "Invalid Refresh Tokens")



