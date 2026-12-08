FROM python:3.12-slim

WORKDIR /app

COPY main.py words.txt ./

ENTRYPOINT ["python", "main.py"]
CMD ["words.txt", "no"]
