from datetime import datetime
from typing import Dict, List

from llm.scheduler_llm import (
    scheduler_llm,
    SCHEDULER_KEYWORDS
)

from utils.logger import log_message


# =========================================================
# SCHEDULER AGENT
# =========================================================

def schedule_task(task: str) -> Dict:

    try:

        # -----------------------------
        # CLEAN INPUT
        # -----------------------------
        task = task.strip()

        if not task:
            return {
                "status": "error",
                "message": "Task cannot be empty."
            }

        task_lower = task.lower()

        # -----------------------------
        # MATCH KEYWORDS
        # -----------------------------
        matched_keywords: List[str] = list({
            keyword
            for keyword in SCHEDULER_KEYWORDS
            if keyword.lower() in task_lower
        })

        # -----------------------------
        # LLM RESPONSE
        # -----------------------------
        schedule_response = scheduler_llm(task)

        # -----------------------------
        # TIMESTAMP
        # -----------------------------
        created_at = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        # -----------------------------
        # LOGGING
        # -----------------------------
        log_message(
            "logs/chat_logs.json",
            f"SCHEDULER_AGENT | {task}"
        )

        # -----------------------------
        # FINAL RESPONSE
        # -----------------------------
        return {
            "status": "success",
            "agent": "scheduler_agent",
            "created_at": created_at,
            "task": task,
            "matched_keywords": matched_keywords,
            "schedule_response": schedule_response
        }

    except Exception as e:

        log_message(
            "logs/error_logs.json",
            f"SCHEDULER_AGENT_ERROR | {str(e)}"
        )

        return {
            "status": "error",
            "agent": "scheduler_agent",
            "message": str(e)
        }