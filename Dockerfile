FROM python:3.9-slim
WORKDIR /app
COPY bot-wb-auto.py .
RUN pip install pyTelegramBotAPI
CMD ["python", "bot-wb-auto.py"]
