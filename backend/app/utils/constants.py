# API Constants
API_VERSION = "v1"
API_PREFIX = f"/api/{API_VERSION}"

# Database Constants
MAX_QUERY_LIMIT = 1000
DEFAULT_QUERY_LIMIT = 100

# Chat Constants
MAX_QUESTION_LENGTH = 500
MAX_HISTORY_SIZE = 100

# Cache Constants
DEFAULT_CACHE_TTL = 3600  # 1 hour

# Rate Limiting
RATE_LIMIT_REQUESTS = 60
RATE_LIMIT_PERIOD = 60  # seconds

# Chart Types
CHART_TYPES = ["bar", "line", "pie", "scatter", "area"]

# Supported LLM Providers
LLM_PROVIDERS = ["gemini", "groq", "ollama"]

# Status Codes
STATUS_SUCCESS = "success"
STATUS_ERROR = "error"
STATUS_PENDING = "pending"

# Appointment Statuses
APPOINTMENT_STATUSES = ["Scheduled", "Completed", "Cancelled", "No-Show"]

# Invoice Statuses
INVOICE_STATUSES = ["Paid", "Pending", "Overdue"]

# Gender Options
GENDERS = ["M", "F"]