# Creating a Volume
docker volume create myvolume

# Using a Volume in a Container
docker run -d -v myvolume:/app/data myimage


# Using a Bind Mount in a Container
docker run -d -v /path/on/host:/app/data myimage # Here, /path/on/host is a specific directory on the host, and /app/data is the mount point inside the container.
