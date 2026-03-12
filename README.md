# FastAPI 项目

一个标准的 FastAPI 项目模板，包含完整的 CRUD 操作和数据库支持。

## 项目结构

```
fastapi_project/
├── app/
│   ├── __init__.py          # 应用包初始化
│   ├── main.py              # FastAPI 主应用
│   ├── models.py            # 数据库模型
│   ├── schemas.py           # Pydantic 模式（数据验证）
│   ├── crud.py              # CRUD 操作
│   └── database.py          # 数据库配置
├── main.py                  # 项目入口文件
├── requirements.txt         # 依赖包
└── README.md               # 项目说明
```

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行项目

### 方式一：使用入口文件

```bash
python main.py
```

### 方式二：使用 uvicorn

```bash
uvicorn app.main:app --reload
```

项目将在 `http://localhost:8000` 启动。

## API 文档

启动项目后，访问以下地址查看 API 文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 数据库

默认使用 SQLite 数据库，数据库文件为 `test.db`。

如需使用其他数据库，请修改 `app/database.py` 中的 `SQLALCHEMY_DATABASE_URL`。

### 创建数据库表

```python
from app.database import engine, Base

Base.metadata.create_all(bind=engine)
```

## 功能特性

- ✅ FastAPI 框架
- ✅ SQLAlchemy ORM
- ✅ Pydantic 数据验证
- ✅ CORS 支持
- ✅ 完整的 CRUD 操作示例
- ✅ 用户模型示例

## 扩展建议

- 添加用户认证（JWT）
- 添加密码哈希（passlib）
- 添加 API 路由和端点
- 添加单元测试
- 添加日志记录
- 添加环境变量配置