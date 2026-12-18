
import keyboard

pressed_keys = set()


def on_key_event(event):
    key = event.name

    if key not in ("a", "d", "w", "s"):
        return

    if event.event_type == "down":
        if key not in pressed_keys:
            pressed_keys.add(key)
            print(f"GEDRÜCKT: {key.upper()}")

            if {"a", "d"}.issubset(pressed_keys):
                print("SOCD-TEST: A + D gleichzeitig")

            if {"w", "s"}.issubset(pressed_keys):
                print("SOCD-TEST: W + S gleichzeitig")

    elif event.event_type == "up":
        if key in pressed_keys:
            pressed_keys.remove(key)
            print(f"LOS: {key.upper()}")


print("Halte A und drücke zusätzlich D.")
print("Danach W und zusätzlich S.")
print("ESC beendet den Test.")

keyboard.hook(on_key_event)

try:
    keyboard.wait("esc")
finally:
    keyboard.unhook_all()
    print("Test beendet.")
