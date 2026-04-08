# base image
FROM python:3.12-slim

#set the working directory
WORKDIR /app

#copy the requirement  and install the dependencies
COPY requirement.txt .
RUN pip install -r requirement.txt

#copy the rest application code 
COPY . .

#expose  the application port 
EXPOSE 8000

#command to start the FastAPI application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
