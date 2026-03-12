"""
FastAPI 主应用文件
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="FastAPI 项目",
    description="一个标准的 FastAPI 项目模板",
    version="1.0.0"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"message": "欢迎使用 FastAPI 项目"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}