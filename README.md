# Docker data preparation service for FluNet Apps

- Simple wrapper around the **10_flunet_preprocessing** package to provide data periodically to several web-apps


# Usage
```

docker volume create flunet_data

docker build -t flunet-preproc:v1.0.0 .

docker run -d --name flunet-preproc-cont -e INTERVAL=21600 -v flunet_data:/data flunet-preproc:v1.0.0

docker logs -f flunet-preproc-cont


```

