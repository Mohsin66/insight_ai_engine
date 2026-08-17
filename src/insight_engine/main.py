"""Command-line entry point for Insight Engine."""

from insight_engine.config import get_settings
from insight_engine.logging_setup import get_logger, setup_logging

logger = get_logger(__name__)


def main() -> None:
    """Run the Insight Engine CLI."""
    setup_logging()
    settings = get_settings()

    logger.info("Insight Engine starting")
    logger.info(
        "LLM: %s (fast: %s) via %s",
        settings.llm_model,
        settings.llm_fast_model,
        settings.ollama_base_url,
    )
    logger.info("Limits: %d sub-questions, %d revisions",
                settings.max_sub_questions, settings.max_revisions)
    logger.debug("Data dir: %s | Reports dir: %s", settings.data_dir, settings.reports_dir)


if __name__ == "__main__":
    main()