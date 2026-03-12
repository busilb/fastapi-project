"""
数据库配置文件
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLite 数据库配置
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

# MySQL 数据库配置示例（取消注释使用）
# SQLALCHEMY_DATABASE_URL = "mysql+pymysql://username:password@localhost/dbname"

# PostgreSQL 数据库配置示例（取消注释使用）
# SQLALCHEMY_DATABASE_URL = "postgresql://username:password@localhost/dbname"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """获取数据库会话"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()