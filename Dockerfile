FROM python:3-alpine

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app/ /app/app/
COPY db/ /app/db/
COPY trader.py balance.py /app/

CMD [ "python", "/app/trader.py" ]
