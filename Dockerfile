FROM python:3.10-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir pyarrow==12.0.1

WORKDIR /app
COPY flight_server.py /app/flight_server.py

EXPOSE 8815

CMD ["python", "/app/flight_server.py"]
