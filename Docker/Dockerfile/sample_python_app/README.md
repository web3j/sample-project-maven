# To build a Dockerfile
docker build -t pythonapp.

# Run the container:
docker run -d -p 5000:50000 pythonapp

# Access using host port
http://localhost:5000