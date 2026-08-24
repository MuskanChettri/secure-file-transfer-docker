FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY sender.py .
COPY sample.txt .

CMD ["python", "sender.py"]