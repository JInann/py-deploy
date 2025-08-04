FROM python:3
COPY src* /src/
RUN cd /src/tos \
    && pip install -r requirements.txt