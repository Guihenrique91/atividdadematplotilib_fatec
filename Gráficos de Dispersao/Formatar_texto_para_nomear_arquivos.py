import unicodedata
import re

def limpar_texto(texto):
    # 1. Remove acentos (Transforma 'á' em 'a', 'ç' em 'c', etc.)
    processado = unicodedata.normalize('NFD', texto)
    processado = processado.encode('ascii', 'ignore').decode('utf-8')
    
    # 2. Troca espaços por underline
    processado = processado.replace(" ", "_")
    
    # 3. Remove caracteres especiais (mantém apenas letras, números e o underline)
    # O ^ dentro do [ ] significa "tudo que NÃO for"
    processado = re.sub(r'[^a-zA-Z0-9_]', '', processado)
    
    return processado

# Teste
frase = input("Digite o texto a ser formatado: ").strip()
frase_formatada = limpar_texto(frase)
print(f"{frase_formatada}.py")