from saka.utils.wake import listen_for_wakeword


def test_listen_for_wakeword():
    def print_woken():
        print("woken")

    listen_for_wakeword(print_woken)
