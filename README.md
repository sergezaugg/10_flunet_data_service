# Docker data preparation service for FluNet Apps

- Simple wrapper around the **10_flunet_preprocessing** package 
- Downloads and provides data periodically via docker volume to several web-apps 

# Usage
```

docker volume create flunet_data              

docker build -t flunet-preproc:v0.0.0 .            

docker run -d --name flunet-preproc -e INTERVAL=21600 -v flunet_data:/data flunet-preproc:v0.0.0            

docker logs -f flunet-preproc                

```

