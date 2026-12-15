# Docker data preparation service for FluNet Apps

[![Python package tests](https://github.com/sergezaugg/10_flunet_data_service/actions/workflows/docker-ci.yml/badge.svg)](https://github.com/sergezaugg/10_flunet_data_service/actions/workflows/docker-ci.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
[![GitHub tag](https://img.shields.io/github/v/tag/sergezaugg/10_flunet_data_service)](https://github.com/sergezaugg/10_flunet_data_service/tags)
![License](https://img.shields.io/badge/license-MIT-green)

- Simple wrapper around the [10_flunet_preprocessing package](https://github.com/sergezaugg/10_flunet_preprocessing)  
- Downloads and provides data periodically via docker volume to several web-apps 

# Build image
```
docker build -t flunet-preproc:v0.0.0 .         
```

# Usage
```
docker volume create flunet_data         

# use def data download interval and parame 
docker run -d --name c1 -v flunet_data:/data flunet-preproc:v0.0.0  
docker logs -f c1 

# use custom data download interval 
docker run -d --name c2 -e INTERVAL=2000 -v flunet_data:/data flunet-preproc:v0.0.0   
docker logs -f c2      

# use custom parameter set (see that INTERVAL is forced >= 1800 seconds)
docker run -d --name c3 -e INTERVAL=500 -e PAR=2 -v flunet_data:/data flunet-preproc:v0.0.0          
docker logs -f c3    

```

### License
[MIT © 2026 Serge Zaugg](LICENSE)

