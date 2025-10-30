from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # LLM Configuration
    llm_provider: str = "openai"
    llm_model: str = "gpt-4-turbo"
    openai_api_key: Optional[str] = None
    
    # Calendly Configuration
    calendly_api_key: Optional[str] = None
    calendly_user_url: Optional[str] = None
    use_mock_calendly: bool = True
    
    # Vector Database Configuration
    vector_db: str = "chromadb"
    vector_db_path: str = "./data/vectordb"
    
    # Clinic Configuration
    clinic_name: str = "HealthCare Plus Clinic"
    clinic_phone: str = "+1-555-123-4567"
    timezone: str = "America/New_York"
    
    # Application Configuration
    backend_port: int = 8000
    frontend_port: int = 3000
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
