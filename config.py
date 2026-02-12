import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai.api_type = "azure"
openai.api_base = os.getenv("AZURE_OPENAI_ENDPOINT")
openai.api_key = os.getenv("AZURE_OPENAI_KEY")
openai.api_version = "2023-07-01-preview"

DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

missing = []
if not openai.api_base:
    missing.append("AZURE_OPENAI_ENDPOINT")
if not openai.api_key:
    missing.append("AZURE_OPENAI_KEY")
if not DEPLOYMENT_NAME:
    missing.append("AZURE_OPENAI_DEPLOYMENT_NAME")

if missing:
    raise RuntimeError(f"Missing environment variables: {', '.join(missing)}")
