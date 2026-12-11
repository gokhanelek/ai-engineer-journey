from collections.abc import AsyncGenerator

import pytest
from api import app
from db.models import Base
from db.session import get_session
from sqlalchemy import NullPool, create_engine
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine


@pytest.fixture(autouse=True)
def setup_clean_db(tmp_path):

    db_file = tmp_path / "test.db"

    # 1. Şema yönetimi için senkron engine
    sync_engine = create_engine(f"sqlite:///{db_file}")
    Base.metadata.create_all(bind=sync_engine)

    # 2. Uygulama ve testlerin kullanacağı asenkron engine ve sessionmaker
    async_engine = create_async_engine(
        f"sqlite+aiosqlite:///{db_file}",
        poolclass=NullPool,
    )
    AsyncTestingSessionLocal = async_sessionmaker(
        bind=async_engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    # 3. FastAPI dependency override fonksiyonu
    async def override_get_session() -> AsyncGenerator[AsyncSession, None]:
        async with AsyncTestingSessionLocal() as session:
            yield session

    app.dependency_overrides[get_session] = override_get_session

    # Testin çalışmasını bekle
    yield AsyncTestingSessionLocal

    app.dependency_overrides.clear()

    Base.metadata.drop_all(bind=sync_engine)
    sync_engine.dispose()

    if db_file.exists():
        db_file.unlink()
