FROM python:3.10-slim

WORKDIR /app

RUN pip install --no-cache-dir pandas pyarrow
COPY pipeline.py pipeline.py

CMD ["python", "pipeline.py"]