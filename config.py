
import os
from pathlib import Path

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATABASE_PATH = BASE_DIR / "resolveai.db"

SANDBOX_DIR = BASE_DIR / "sandbox"
SANDBOX_DIR.mkdir(parents=True, exist_ok=True)

DOCUMENTATION_DIR = BASE_DIR / "docs"

# --------------------------------------------------
# APPLICATION CONFIGURATION
# --------------------------------------------------

APP_NAME = "ResolveAI"

DEBUG = os.getenv("DEBUG", "true").lower() == "true"

HOST = os.getenv("HOST", "127.0.0.1")

PORT = int(os.getenv("PORT", "5000"))

SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "resolveai-local-development-key"
)

# --------------------------------------------------
# LOCAL LANGUAGE MODEL
# --------------------------------------------------

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/chat"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen3:4b"
)

OLLAMA_TIMEOUT = int(
    os.getenv("OLLAMA_TIMEOUT", "180")
)

LLM_TEMPERATURE = 0.2

# --------------------------------------------------
# AGENT EXECUTION LIMITS
# --------------------------------------------------

MAX_AGENT_STEPS = 8

MAX_RETRIES = 2

MAX_CONVERSATION_MESSAGES = 20

# --------------------------------------------------
# HUMAN APPROVAL
# --------------------------------------------------

APPROVAL_REQUIRED_ACTIONS = [
    "apply_code_patch",
    "resolve_requirement_conflict",
    "change_compliance_policy",
    "production_deployment"
]

# --------------------------------------------------
# SANDBOX SAFETY
# --------------------------------------------------

ALLOW_PRODUCTION_WRITES = False

SANDBOX_TIMEOUT = 15

MAX_SANDBOX_FILES = 20

ALLOWED_TEST_COMMANDS = [
    "pytest"
]
