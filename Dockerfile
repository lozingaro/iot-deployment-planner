FROM python:alpine
MAINTAINER Stefano Pio Zingaro<stefanopio.zingaro@unibo.it>

COPY requirements.txt /requirements.txt
RUN pip install --upgrade pip
RUN pip install -r /requirements.txt

COPY src/zephyrus.py /app/zephyrus.py
COPY src/fogtorch.py /app/fogtorch.py
COPY src/foehn.py /app/foehn.py
COPY src/runner.py /app/runner.py
COPY src/app.sh /app/app.sh
WORKDIR /app

CMD ['sh', 'app.sh']
