
# python src/run_preprocessing.py

# cmd
# set INTERVAL=21600
# set INTERVAL=10
# echo %INTERVAL%
# python src/run_preprocessing.py


""" 
# run directly 

docker build -t sergezaugg/flunet-preprocessor:1.0.0 .

docker volume create flunet_data

docker run -d --name flunet-preprocessor-test                   -v flunet_data:/data sergezaugg/flunet-preprocessor:1.0.0
docker run -d --name flunet-preprocessor-test -e INTERVAL=21600 -v flunet_data:/data sergezaugg/flunet-preprocessor:1.0.0
docker run -d --name flunet-preprocessor-test -e INTERVAL=10    -v flunet_data:/data sergezaugg/flunet-preprocessor:1.0.0

docker logs -f flunet-preprocessor-test

"""
