FROM python:3.9

# Set the working directory
WORKDIR /app

# Copy the app files to the container
COPY app.py /app

# Install dependencies
RUN pip install flask

# Run the application
CMD ["python", "app.py"]

#Expose the application
EXPOSE 5000
