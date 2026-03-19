import logging

logging.basicConfig(
    filename='app.log',                  #-->creating a file
    filemode='w',                        #-->giving command to write in a file
    level=logging.DEBUG,                 #-->basic conflict
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt = '%Y-%m-%d %H-%M-%S'
)
