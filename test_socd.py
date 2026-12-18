
from core.socd import SOCDProcessor

socd = SOCDProcessor()
socd.set_enabled(True)


def test(key, pressed):
    action = "DOWN" if pressed else "UP"
    result = socd.process(key, pressed)

    print(f"{key.upper()} {action}: {result}")


test("a", True)
test("d", True)
test("d", False)
test("a", False)
