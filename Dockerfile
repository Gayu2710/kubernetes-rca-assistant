FROM python:3.9
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY slm.py /app/slm.py
RUN pip install requests
CMD ["python","-u","/app/slm.py"]

