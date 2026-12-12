import httpx
from fastapi import HTTPException, status
from ollama import AsyncClient, ResponseError
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas import MonthlyReportResponse
from app.services.report_service import get_monthly_report
from app.services.user_service import get_user_by_id


async def get_ai_report_monthly(user_id:int, year: int, month: int, session: AsyncSession):

    result_dict = await get_monthly_report(user_id=user_id, year=year, month=month, session=session)

    report = MonthlyReportResponse(**result_dict)
    report_json = report.model_dump_json()

    client = AsyncClient(host="http://localhost:11434", timeout=60.0)

    try:

        response = await client.chat(
            model="qwen3:1.7b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Ты финансовый помощник. "
                        "Отвечай на русском языке. "
                        "Не придумывай финансовые показатели. "
                        "Оцени баланс и выдели самую затратную категорию. "
                        "Предложи одну практическую рекомендацию. "
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"{report_json}"
                    ),
                },
            ],
            think=False,
            options={"num_predict": 250},
        )
    except (httpx.RequestError, ResponseError) as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Локальная AI-модель недоступна"
        ) from error
    return response.message.content