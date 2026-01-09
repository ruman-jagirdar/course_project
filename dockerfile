
FROM python:3.12-slim
WORKDIR /hotel_billing
COPY . .
RUN pip install --no-cache-dir pytest
RUN pytest -v
ENTRYPOINT ["python","hotel_billing.py"]
