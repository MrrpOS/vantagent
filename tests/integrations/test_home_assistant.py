from saka.integrations.home_assistant import get_areas, get_devices


def test_get_areas():
    areas = get_areas()
    print(areas)


def test_get_devices():
    devices = get_devices()
    print(devices)
