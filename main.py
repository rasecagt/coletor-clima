from client.open_meteo import WeatherApiError, fetch_current_weather
from config.settings import (
    BASE_URL,
    CURRENT_VARS,
    LATITUDE,
    LONGITUDE,
    REQUEST_TIMEOUT_SECONDS,
)


def main() -> None:
    try:
        reading = fetch_current_weather(
            base_url=BASE_URL,
            latitude=LATITUDE,
            longitude=LONGITUDE,
            current_vars=CURRENT_VARS,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
    except WeatherApiError as exc:
        print(f"[ERRO] {exc}")
        return

    print("Leitura obtida com sucesso:")
    for key, value in reading.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()