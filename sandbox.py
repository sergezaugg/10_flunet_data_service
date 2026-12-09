

# python src/run_preprocessing.py


""" 
# run directly 

docker build -t sergezaugg/flunet-preprocessor:1.0.0 .

docker volume create flunet_data

docker run -d --name flunet-preprocessor-test --restart no -v flunet_data:/data sergezaugg/flunet-preprocessor:1.0.0






docker logs -f flunet-preprocessor-test

docker exec flunet-preprocessor-test ls -lh /data


"""
