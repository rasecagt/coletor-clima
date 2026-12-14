import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen



class WeatherApiError(Exception):
    """Erro controlado ao consultar ou interpretar a API de clima."""


def fetch_current_weather(
    base_url: str,
    latitude: float,
    longitude: float,
    current_vars: str,
    timeout: int = 10,
) -> dict:
    params = urlencode(
        {
            "latitude": latitude,
            "longitude": longitude,
            "current": current_vars,
        }
    )
    url = f"{base_url}?{params}"

    try:
        with urlopen(url, timeout=timeout) as response:
            if response.status != 200:
                raise WeatherApiError(f"Status HTTP inesperado: {response.status}")
            raw_body = response.read().decode("utf-8")
    except HTTPError as exc:
        print(exc.code)
        print(exc.geturl())
        print(exc.read().decode("UTF-8", errors="replace"))
        exc.close()
        if getattr(exc, "response", None) is not None:
            print("Corpo do erro:", exc.response.text)        
        raise WeatherApiError(f"Erro HTTP {exc.code} ao chamar a API.") from exc
    except URLError as exc:
        raise WeatherApiError(f"Falha de rede ou timeout: {exc.reason}") from exc
    except TimeoutError as exc:
        raise WeatherApiError("Tempo limite da requisicao esgotado.") from exc

    payload = json.loads(raw_body)
    current = payload.get("current")
    if not isinstance(current, dict):
        raise WeatherApiError("Resposta da API sem o objeto 'current'.")

    return {
        "observed_at": current.get("time"),
        "temperature_c": current.get("temperature_2m"),
        "humidity_pct": current.get("relative_humidity_2m"),
        "wind_speed_kmh": current.get("wind_speed_10m"),
        "precipitation_mm": current.get("precipitation"),
    }