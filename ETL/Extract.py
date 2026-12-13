import pandas as pd
import requests 

base_url="https://fakestoreapi.com/"

def product_extract():
    url=f"{base_url}/products"

    req=requests.get(url)
    req.raise_for_status()

    data=req.json()

    p_data=pd.DataFrame(data)

    return p_data

def  user_extract():
    url=f"{base_url}/users"
    req=requests.get(url)

    req.raise_for_status()

    data=req.json()

    U_data=pd.DataFrame(data)

    return U_data
