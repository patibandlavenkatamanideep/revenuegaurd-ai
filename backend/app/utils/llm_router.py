from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.language_models import BaseChatModel
from app.config import settings
from app.utils.logging import get_logger

logger = get_logger(__name__)


def get_llm(severity_score: int = 0, force_premium: bool = False) -> BaseChatModel:
    """Return the appropriate LLM based on severity score for cost-aware routing."""
    use_premium = force_premium or severity_score >= settings.llm_premium_severity_threshold

    model_name = settings.llm_premium_model if use_premium else settings.llm_cheap_model

    logger.info(
        "llm_router.selected",
        model=model_name,
        severity_score=severity_score,
        use_premium=use_premium,
    )

    try:
        return ChatOpenAI(
            model=model_name,
            api_key=settings.openai_api_key,
            temperature=0,
        )
    except Exception:
        logger.warning("llm_router.openai_failed_using_fallback")
        return ChatAnthropic(
            model=settings.llm_fallback_model,
            api_key=settings.anthropic_api_key,
            temperature=0,
        )
