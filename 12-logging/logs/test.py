from logger import logging

def add(a,b):

  logging.debug('the adder operation is taking place')
  return a+b

logging.debug('the adder function is called')
add(10,15)