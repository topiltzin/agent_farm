Create a Python API with FastAPI and two endpoints:
- GET /weather?country=Mexico: current weather in the country's capital, using Open-Meteo (no API key).
- GET /time?country=Mexico: current local time in the capital. Say which time zone was used.

Requirements:
- Accept country names with or without accents.
- Unknown country returns 404; weather service failure returns 502.
- Tests must mock external calls.
- Include requirements.txt and a README with run instructions.
   Many countries have several time zones and climates, so "the capital" removes the guesswork.
