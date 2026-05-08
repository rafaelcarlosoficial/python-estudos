import logging

logging.basicConfig(level=logging.DEBUG, filename='app.log', format='%(levelname)s - %(message)s')

try: 
    email = input('Digite seu email:')
    senha = input('Digite sua senha bancária:')
    if senha == '1234':
        logging.info(f'{email} entrou em sua conta bancária')
except ValueError as error:
    print('Por favor digitar apenas números')
    logging.warning(error)
