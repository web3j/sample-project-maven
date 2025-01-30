# To build a Dockerfile
docker build -t my-nginx .

# Run the container:
docker run -d -p 80:80 my-nginx

# Access using host port
http://localhost:80
