import requests, os, json


def get_areas() -> list[str]:
    url = os.getenv("HOME_ASSISTANT_ADDRESS")
    token = os.getenv("HOME_ASSISTANT_TOKEN")
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.post(
        f"{url}/api/template",
        headers=headers,
        json={"template": "{{ areas() | map('area_name') | list | tojson }}"},
    )

    areas = response.json()

    # print(f"Areas: {areas}")

    return areas


def get_devices() -> list[str]:
    url = os.getenv("HOME_ASSISTANT_ADDRESS")
    token = os.getenv("HOME_ASSISTANT_TOKEN")
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.get(f"{url}/api/states", headers=headers)

    devices = sorted(
        {
            s["attributes"]["friendly_name"]
            for s in response.json()
            if s["entity_id"].split(".")[0]
            in ("light", "fan", "switch", "media_player")
            and "friendly_name" in s["attributes"]
        }
    )

    return devices


def turn_on_device(area: str | None, device: str) -> bool:
    url = os.getenv("HOME_ASSISTANT_ADDRESS")
    token = os.getenv("HOME_ASSISTANT_TOKEN")
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.post(
        f"{url}/api/intent/handle",
        headers=headers,
        json={"name": "HassTurnOn", "data": {"area": area, "name": device}},
    )

    return response.ok


def turn_off_device(area: str | None, device: str) -> bool:
    url = os.getenv("HOME_ASSISTANT_ADDRESS")
    token = os.getenv("HOME_ASSISTANT_TOKEN")
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.post(
        f"{url}/api/intent/handle",
        headers=headers,
        json={"name": "HassTurnOff", "data": {"area": area, "name": device}},
    )

    return response.ok
