import requests
import hashlib

def validar_estudante(numero, bi):
    if numero == "2023001" and bi == "123456789LA":
        return {"valido": True, "curso": "Engenharia Informática"}

    if numero == "2023002" and bi == "111111111LA":
        return {"valido": True, "curso": "Redes de Computadores"}

    if numero == "2023003" and bi == "222222222LA":
        return {"valido": True, "curso": "Informática de Gestão"}
    
    if numero == "2023004" and bi == "333333333Ho":
        return {"valido": True, "curso": "Informática de Gestão"}
    # se falhar, retorna inválido
    return {"valido": False}
    
    # 🔹 simula chamada à API da instituição
    # substitui a URL real depois
    '''url = "https://api.instituicao.com/validar-estudante"
    payload = {"numero": numero, "bi": bi}

    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            return response.json()
    except Exception:
        pass'''

    

def hash_bi(bi):
    return hashlib.sha256(bi.encode()).hexdigest()