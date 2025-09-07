FROM python:3.9.13

RUN mkdir -p /usr/local/app
WORKDIR /usr/local/app

COPY requirements.txt requirements.txt
RUN python3.9 -m pip install -r requirements.txt

COPY main.py main.py
COPY Dataset.xlsx Dataset.xlsx
COPY charts_data.py charts_data.py
COPY main.css main.css
ADD  images images

EXPOSE 8000

CMD ["python3.9", "main.py", "--host=0.0.0.0", "--port=8000"]
