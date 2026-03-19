import logging 

## logging settings

logging.basicConfig(
  level=logging.DEBUG,
  format = '%(asctime)s-%(name)s-%(levelname)s-%(message)s',
  datefmt = '%Y-%m-%d %H:%M:%S',
  handlers=[
    logging.FileHandler("app1.log"),
    logging.StreamHandler()
  ]
)

logger = logging.getLogger("Arithmethicaap")

def add(a,b):
  result=a+b
  logger.debug(f"adding {a} + {b} = {result}")
  return result

def sub(a,b):
  result=a-b
  logger.debug(f"subtract{a} - {b} = {result}")
  return result

def mul(a,b):
  result=a*b
  logger.debug(f"multiply {a} * {b} = {result}")
  return result

def div(a,b):
  try:
    result = a/b
    logger.debug(f"divide {a} / {b} = {result}")
    return result
  except ZeroDivisionError:
    logger.error("divide by zero error")
    return None

add(10,15)
sub(15,10)
mul(10,10)
div(20,0)


