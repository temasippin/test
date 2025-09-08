from sqlalchemy import Boolean, Date, Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base
from .mixins.created_at import CreatedAtMixin
from .mixins.int_id_pk import IntIdPkMixin


class DmMagnit(IntIdPkMixin, Base):
    # Основные поля
    month_of_monitoring: Mapped[str] = mapped_column(String, name="Месяц мониторинга", nullable=True)
    region: Mapped[str] = mapped_column(String, name="Регион", nullable=True)
    city_atp: Mapped[str] = mapped_column(String, name="Город АТП", nullable=True)
    city: Mapped[str] = mapped_column(String, name="Город", nullable=True)
    company: Mapped[str] = mapped_column(String, name="Компания", nullable=True)
    rank: Mapped[str] = mapped_column(String, name="Ранг", nullable=True)
    company_page: Mapped[str] = mapped_column(String, name="Страница компании", nullable=True)
    company_activities: Mapped[str] = mapped_column(String, name="Сферы деятельности компании", nullable=True)
    position_magnit: Mapped[str] = mapped_column(String, name="Должность Магнит", nullable=True)
    vacancy_name: Mapped[str] = mapped_column(String, name="Название вакансии", nullable=True)
    vacancy_page: Mapped[str] = mapped_column(String, name="Страница вакансии", nullable=True)
    vacancy_specializations: Mapped[str] = mapped_column(String, name="Специализации вакансии", nullable=True)

    # Даты
    creation_date: Mapped[Date] = mapped_column(Date, name="Дата создания", nullable=True)
    last_publication_date: Mapped[Date] = mapped_column(Date, name="Дата последней публикации", nullable=True)
    last_modification_date: Mapped[Date] = mapped_column(Date, name="Дата последнего изменения", nullable=True)

    # Зарплата
    salary_specified: Mapped[str] = mapped_column(String, name="Зарплата указана", nullable=True)
    salary_from: Mapped[Float] = mapped_column(Float, name="Зарплата от", nullable=True)
    salary_to: Mapped[Float] = mapped_column(Float, name="Зарплата до", nullable=True)
    salary_calculated: Mapped[Float] = mapped_column(Float, name="ЗП расчет", nullable=True)
    salary_currency: Mapped[str] = mapped_column(String, name="Валюта зарплаты", nullable=True)

    # Условия работы
    work_schedule: Mapped[str] = mapped_column(String, name="График работы", nullable=True)
    employment_type: Mapped[str] = mapped_column(String, name="Тип занятости", nullable=True)
    work_experience: Mapped[str] = mapped_column(String, name="Опыт работы", nullable=True)
    vacancy_description: Mapped[str] = mapped_column(String, name="Описание вакансии", nullable=True)
    company_description: Mapped[str] = mapped_column(String, name="Описание компании", nullable=True)
    watch: Mapped[bool] = mapped_column(Boolean, name="Вахта", nullable=True)

    # Нормы смен
    shift_norm_competitor: Mapped[int] = mapped_column(Integer, name="Норма смен Конкурент", nullable=True)
    shift_norm_magnit: Mapped[int] = mapped_column(Integer, name="Норма смен Магнит", nullable=True)

    # Фильтры
    master_filter: Mapped[str] = mapped_column(String, name="Мастер фильтр", nullable=True)
    exclude_entrepreneur: Mapped[bool] = mapped_column(Boolean, name="Исключаем ИП", nullable=True)
    exclude_recruitment_agencies: Mapped[bool] = mapped_column(Boolean, name="Исключаем кадровые агентства", nullable=True)
    exclude_agencies_our_filter: Mapped[str] = mapped_column(String, name="Исключаем агентства (наш фильтр)", nullable=True)
    exclude_irrelevant_vacancies: Mapped[bool] = mapped_column(Boolean, name="Исключаем нерелевантные вакансии", nullable=True)

    # Контрольные поля
    salary_currency_control: Mapped[bool] = mapped_column(Boolean, name="Валюта зарплаты (контроль)", nullable=True)
    salary_specified_control: Mapped[bool] = mapped_column(Boolean, name="Зарплата указана (контроль)", nullable=True)

    # Дополнительные фильтры
    exclude_with_personal_car_description: Mapped[bool] = mapped_column(
        Boolean, name="Исключаем с личным авто (описание)", nullable=True
    )
    exclude_passenger_cars_description: Mapped[bool] = mapped_column(
        Boolean, name="Исключаем легковые авто (описание)", nullable=True
    )
    exclude_with_personal_car_position: Mapped[bool] = mapped_column(
        Boolean, name="Исключаем с личным авто (должность)", nullable=True
    )

    # Словари и проверки
    schedule_dictionary: Mapped[str] = mapped_column(String, name="График словарь", nullable=True)
    schedule_vacancy: Mapped[str] = mapped_column(String, name="График вакансия", nullable=True)
    rank_check: Mapped[str] = mapped_column(String, name="Проверка Ранг", nullable=True)

    source_type: Mapped[str] = mapped_column(String, name="Источник загрузки данных", nullable=True)
    uploaded_at: Mapped[Date] = mapped_column(Date, name="Дата загрузки данных", nullable=True)
