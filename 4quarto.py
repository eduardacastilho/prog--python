status = 200


match status:
    case 200:
        print('Sucesso!')
    case 404:
        print('Não encontrado.')
    case 500 | 501:
        print('Erro de servidor.')
    case _ :
        print('Status desconhecido.')