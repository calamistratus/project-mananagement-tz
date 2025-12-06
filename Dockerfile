FROM python:13.3-slim

WORKDIR /app/

RUN apt-get update
RUN apt-get install -y gcc

RUN pip install --upgrade pip
RUN pip install poetry

COPY pyproject.toml poetry.lock ./

RUN poetry config virtualenvs.create false
RUN poetry install --no-root

COPY /app/  .
ENV PYTHONPATH=./

CMD ["uvicorn", "main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"]