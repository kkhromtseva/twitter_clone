from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.api import routes_medias, routes_users, routes_tweets
from src.api.crud.insert_data_in_tables import create_tables
from src.core.models.db_helper import db_helper


@asynccontextmanager
async def lifespan(app: FastAPI):
    # после первого запуска проекта, закомментировать или удалить эту строчку
    #await create_tables()
    yield
    await db_helper.dispose()


main_app = FastAPI(lifespan=lifespan)
main_app.include_router(routes_users.users_route)
main_app.include_router(routes_tweets.tweets_route)
main_app.include_router(routes_medias.medias_route)


#if __name__ == "__main__":
#    uvicorn.run("main:app", host="0.0.0.0", port=8000)