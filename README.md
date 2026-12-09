# Docker data preparation service for FluNet Apps

[![Python package tests](https://github.com/sergezaugg/10_flunet_data_service/actions/workflows/docker-ci.yml/badge.svg)](https://github.com/sergezaugg/10_flunet_data_service/actions/workflows/docker-ci.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)
[![GitHub tag](https://img.shields.io/github/v/tag/sergezaugg/10_flunet_data_service)](https://github.com/sergezaugg/10_flunet_data_service/tags)
![License](https://img.shields.io/badge/license-MIT-green)


- Simple wrapper around the [10_flunet_preprocessing package](https://github.com/sergezaugg/10_flunet_preprocessing)  
- Downloads and provides data periodically via docker volume to several web-apps 

# Usage
```

docker volume create flunet_data              

docker build -t flunet-preproc:v0.0.0 .            

docker run -d --name flunet-preproc -e INTERVAL=21600 -v flunet_data:/data flunet-preproc:v0.0.0            

docker logs -f flunet-preproc                

```

### License
[MIT © 2026 Serge Zaugg](LICENSE)

