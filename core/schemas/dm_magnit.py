from datetime import date
from decimal import Decimal
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class DmMagnitBase(BaseModel):
    month_of_monitoring: Optional[str] = Field(..., alias="Месяц мониторинга")
    region: Optional[str] = Field(..., alias="Регион")
    city_atp: Optional[str] = Field(..., alias="Город АТП")
    city: Optional[str] = Field(..., alias="Город")
    company: Optional[str] = Field(..., alias="Компания")
    rank: Optional[str] = Field(..., alias="Ранг")
    company_page: Optional[str] = Field(..., alias="Страница компании")
    company_activities: Optional[str] = Field(..., alias="Сферы деятельности компании")
    position_magnit: Optional[str] = Field(..., alias="Должность Магнит")
    vacancy_name: Optional[str] = Field(..., alias="Название вакансии")
    vacancy_page: Optional[str] = Field(..., alias="Страница вакансии")
    vacancy_specializations: Optional[str] = Field(..., alias="Специализации вакансии")
    creation_date: Optional[date] = Field(..., alias="Дата создания")
    last_publication_date: Optional[date] = Field(..., alias="Дата последней публикации")
    last_modification_date: Optional[date] = Field(..., alias="Дата последнего изменения")
    salary_specified: Optional[str] = Field(..., alias="Зарплата указана")
    salary_from: Optional[Decimal] = Field(..., alias="Зарплата от")
    salary_to: Optional[Decimal] = Field(..., alias="Зарплата до")
    salary_calculated: Optional[Decimal] = Field(..., alias="ЗП расчет")
    salary_currency: Optional[str] = Field(..., alias="Валюта зарплаты")
    work_schedule: Optional[str] = Field(..., alias="График работы")
    employment_type: Optional[str] = Field(..., alias="Тип занятости")
    work_experience: Optional[str] = Field(..., alias="Опыт работы")
    vacancy_description: Optional[str] = Field(..., alias="Описание вакансии")
    company_description: Optional[str] = Field(..., alias="Описание компании")
    watch: Optional[bool] = Field(..., alias="Вахта")
    shift_norm_competitor: Optional[int] = Field(..., alias="Норма смен Конкурент")
    shift_norm_magnit: Optional[int] = Field(..., alias="Норма смен Магнит")
    master_filter: Optional[str] = Field(..., alias="Мастер фильтр")
    exclude_entrepreneur: Optional[bool] = Field(..., alias="Исключаем ИП")
    exclude_recruitment_agencies: Optional[bool] = Field(..., alias="Исключаем кадровые агентства")
    exclude_agencies_our_filter: Optional[str] = Field(..., alias="Исключаем агентства (наш фильтр)")
    exclude_irrelevant_vacancies: Optional[bool] = Field(..., alias="Исключаем нерелевантные вакансии")
    salary_currency_control: Optional[bool] = Field(..., alias="Валюта зарплаты (контроль)")
    salary_specified_control: Optional[bool] = Field(..., alias="Зарплата указана (контроль)")
    exclude_with_personal_car_description: Optional[bool] = Field(..., alias="Исключаем с личным авто (описание)")
    exclude_passenger_cars_description: Optional[bool] = Field(..., alias="Исключаем легковые авто (описание)")
    exclude_with_personal_car_position: Optional[bool] = Field(..., alias="Исключаем с личным авто (должность)")
    schedule_dictionary: Optional[str] = Field(..., alias="График словарь")
    schedule_vacancy: Optional[str] = Field(..., alias="График вакансия")
    rank_check: Optional[str] = Field(..., alias="Проверка Ранг")
    source_type: Optional[str] = Field(..., alias="Источник загрузки данных")
    uploaded_at: Optional[date] = Field(..., alias="Дата загрузки данных")

    class Config:
        validate_by_name = True
        from_attributes = True


class DmMagnitResponse(DmMagnitBase):
    id: int

    class Config:
        from_attributes = True


class DmMagnitListResponse(BaseModel):
    items: List[DmMagnitResponse]
    total: int
    page: int
    per_page: int
    total_pages: int


class DmMagnitFilter(BaseModel):
    date_from: Optional[date] = Field(None, description="Фильтр от даты (включительно)")
    date_to: Optional[date] = Field(None, description="Фильтр до даты (включительно)")
    sources: Optional[List[str]] = Field(None, description="Список источников для фильтрации")
    page: int = Field(1, ge=1, description="Номер страницы")
    per_page: int = Field(1000, ge=1, le=1000, description="Количество записей на странице")
