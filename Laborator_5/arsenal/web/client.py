
import requests
from arsenal.comun import TIMEOUT

sesiune = requests.Session()


def cere(url, **kw):
    return sesiune.get(url, timeout=TIMEOUT, **kw)


def exista(url):
    return cere(url).status_code == 200


def autentificare_dvwa(adresa):
    baza = adresa.rstrip("/")

    login = sesiune.post(
        baza + "/login.php",
        data={
            "username": "admin",
            "password": "password",
            "Login": "Login"
        },
        timeout=TIMEOUT
    )

    if login.status_code != 200 or "login.php" in login.url:
        raise RuntimeError("Autentificarea a esuat")

    pagina = sesiune.get(
        baza + "/security.php",
        timeout=TIMEOUT
    )

    if pagina.status_code != 200 or "login.php" in pagina.url:
        raise RuntimeError("Accesul la pagina Security a esuat")

    securitate = sesiune.post(
        baza + "/security.php",
        data={
            "security": "low",
            "seclev_submit": "Submit"
        },
        timeout=TIMEOUT
    )

    if securitate.status_code != 200 or "login.php" in securitate.url:
        raise RuntimeError("Setarea nivelului LOW a esuat")

    sesiune.cookies.set("security", "low", path="/")

    return login
