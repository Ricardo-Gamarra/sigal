from cryptography.fernet import Fernet#PARA CRIPTOGRAFAR E DESCRIPTOGRAFAR DADOS.

def gerar_chave_e_criptografar(arquivo_chave):
    """Gera uma chave secreta e a salva em um arquivo especificado."""
   
    arquivo_chave = input("Digite o nome do arquivo para salvar a chave (ex: minha_chave.key): ")

    # Gerar chave
    chave = Fernet.generate_key()
   
    # Salvar a chave no arquivo especificado
    with open(f'{arquivo_chave}.key', "wb") as chave_arquivo:
        chave_arquivo.write(chave)
   
    print(f"✅ Chave secreta gerada e salva em '{arquivo_chave}.key'. Guarde esse arquivo com segurança!")

    # Carregar a chave secreta
    with open(f'{arquivo_chave}.key', "rb") as chave_arquivo:
        chave = chave_arquivo.read()

    fernet = Fernet(chave)

    # Usuário e senha
    usuario = input("Digite o nome do usuário que quer criptografar: ")
    senha = input("Digite a senha a ser criptografada: ")

    # Criptografar os dados
    usuario_cript = fernet.encrypt(usuario.encode())
    senha_cript = fernet.encrypt(senha.encode())

    # Salvar os dados criptografados em um arquivo
    with open(f'{arquivo_chave}.enc', "wb") as arquivo:
        arquivo.write(usuario_cript + b"\n" + senha_cript)

    print("Usuário e senha foram criptografados e salvos com sucesso!")

#gerar_chave_e_criptografar(arquivo_chave="senha.key")
##############################################################################################################################

def descriptografar (arquvivo_chave, enc):

    # Carregar a chave secreta
    with open(f'{arquvivo_chave}', "rb") as chave_arquivo:
        arquvivo_chave = chave_arquivo.read()

    fernet = Fernet(arquvivo_chave)

    # Ler os dados criptografados
    with open(f'{enc}', "rb") as arquivo:
        linhas = arquivo.readlines()
        usuario_cript, senha_cript = linhas

    # Descriptografar os dados
    usuario = fernet.decrypt(usuario_cript).decode()
    senha = fernet.decrypt(senha_cript).decode()
    
    return(usuario,senha)


