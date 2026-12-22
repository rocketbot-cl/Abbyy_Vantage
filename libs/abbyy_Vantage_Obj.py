import math
import requests

def request(method, url, timeout=None, **kwargs):
    DEFAULT_CONNECT_TIMEOUT = 30
    DEFAULT_READ_TIMEOUT = 300
    GET_READ_TIMEOUT = 60

    if timeout in (None, ""):
        timeout = (DEFAULT_CONNECT_TIMEOUT,
                   GET_READ_TIMEOUT if method.upper() == "GET" else DEFAULT_READ_TIMEOUT)
    else:
        message = "El timeout debe ser un número finito mayor que 0 segundos."
        try:
            values = timeout if isinstance(timeout, (tuple, list)) else (timeout, timeout)
            if len(values) != 2:
                raise ValueError
            timeout = tuple(float(value) for value in values)
        except (TypeError, ValueError, OverflowError):
            raise ValueError(message)
        if not all(math.isfinite(value) and value > 0 for value in timeout):
            raise ValueError(message)

    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"Server did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as error:
        raise Exception(f"Connection error: {error}")
    
import sys
import time

class Abbyy_Vantage_Obj:

    def __init__(self, username, password, timeout_opcional=None):
        self.username = username
        self.password = password
        self.timeout_opcional = timeout_opcional
        self.accessToken = ""
        self.skills = ""

    def requestToken(self):

        if not self.accessToken:
            data = {"grant_type":"password", 
                    "scope":"openid permissions", 
                    "username":f"{self.username}", 
                    "password":f"{self.password}", 
                    "client_id":"ABBYY.Vantage", 
                    "client_secret":"f3ec6136-6ccc-75a1-3780-caeef723e998"}
            
            r = request('POST', "https://vantage-us.abbyy.com/auth/connect/token",
                        timeout=self.timeout_opcional, data=data)
            
            if (r.status_code == 200):
                a = r.json()
                self.accessToken = a["access_token"]
        
        # return(self.accessToken)

    def getSkills(self):

        headers = {"Authorization": f"Bearer {self.accessToken}"}

        if not (self.skills):

            r = request('GET', "https://vantage-us.abbyy.com/api/publicapi/v1/skills",
                        timeout=self.timeout_opcional, headers=headers)

            if r.status_code == 200:
                a = r.json()
                self.skills = a
        
        return(self.skills)

    def transaction(self, skillId, fileToRead):

        headers = {"accept":"text/plain", "Authorization": f"Bearer {self.accessToken}"}

        files = {
            "Files": open(fileToRead, 'rb')
        }


        r = request('POST', f"https://vantage-us.abbyy.com/api/publicapi/v1/transactions/launch?skillId={skillId}",
                    timeout=self.timeout_opcional, headers=headers, files=files)
        a = r.json()
        print(a)
        transactionId = a["transactionId"]

        status = ""
        fileId = ""

        headers = {"Authorization": f"Bearer {self.accessToken}"}

        while not (status == "Processed"):

            
            r = request('GET', f"https://vantage-us.abbyy.com/api/publicapi/v1/transactions/{transactionId}",
                        timeout=self.timeout_opcional, headers=headers)
            a = r.json()
            status = a["status"]

            time.sleep(5)

        fileId = a["documents"][0]["resultFiles"][0]["fileId"]

        r = request('GET', f"https://vantage-us.abbyy.com/api/publicapi/v1/transactions/{transactionId}/files/{fileId}/download",
                    timeout=self.timeout_opcional, headers=headers)

        lastResult = r.content.decode()
        return (lastResult)

