FROM python:3-alpine

# Copy requirements first for better caching
COPY requirements.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements.txt

COPY app/ /app
COPY db/ /db
COPY trader.py balance.py /app/

CMD [ "python", "/app/trader.py" ]
