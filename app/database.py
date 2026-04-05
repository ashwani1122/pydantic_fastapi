from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. Database URL (We are still using SQLite for now)
DATABASE_URL = "sqlite+aiosqlite:///./todos.db"

# 2. Create the asynchronous engine
engine = create_async_engine(DATABASE_URL, echo=True)

# 3. Create the session maker
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

# 4. Base class for our models to inherit from
Base = declarative_base()

# 5. Dependency to get DB session for our routes
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session