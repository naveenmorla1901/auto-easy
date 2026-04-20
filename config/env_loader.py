import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

def env(key: str, default: str = "") -> str:
    return os.getenv(key, default)

def env_int(key: str, default: int = 0) -> int:
    val = os.getenv(key)
    return int(val) if val is not None else default

def env_bool(key: str, default: bool = False) -> bool:
    val = os.getenv(key)
    if val is None:
        return default
    return val.lower() in ("true", "1", "yes")
