from fastapi import FastAPI
from routes.order_routes import order_route
from routes.auth_routes import auth_route
from fastapi_jwt_auth import AuthJWT
from schema_pydantic import Settings

app = FastAPI()
@app.get("/")
def root():
    return "Welcome to default page"

@AuthJWT.load_config
def get_config():
    return Settings()

app.include_router(order_route)
app.include_router(auth_route)