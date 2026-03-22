from fastapi import APIRouter, Depends, status

from app.core.base import BaseGenerator

from app.model.health import Health
from app.model.prompt import Prompt

from app.service.llama_generator import get_llama_generator

router = APIRouter()

@router.post("/generate", status_code=status.HTTP_201_CREATED)
async def generate(
        prompt: Prompt = Depends(),
        generator: BaseGenerator = Depends(get_llama_generator)):
    """Generate Response from LLM Model"""
    return await generator.generate(
        prompt=prompt.prompt,
        max_tokens=prompt.max_tokens,
        temperature=prompt.temperature,
    )

@router.get('/health')
async def health():
    """Get health of the API"""
    return Health(status='ok')