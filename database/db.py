from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from configs.settings import settings

DATABASE_URL = settings.DATABASE_URL

engine = create_async_engine(
    DATABASE_URL, pool_pre_ping=False, pool_recycle=3600, echo_pool=False
)

async_session = async_sessionmaker(bind=engine)


async def get_async_session():
    async with async_session() as session:
        async with session.begin():
            yield session