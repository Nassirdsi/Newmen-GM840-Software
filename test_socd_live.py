
import keyboard

from core.socd import SOCDProcessor

socd = SOCDProcessor()
socd.set_enabled(True)

WATCHED_KEYS = {"a", "d", "w", "s"}


def on_key_event(event):
    if event.name not in WATCHED_KEYS:
        return

    if event.event_type == "down":
        pressed = True
    elif event.event_type == "up":
        pressed = False
    else:
        return

    result = socd.process(event.name, pressed)

    if result:
        print(f"{event.name.upper()} {'DOWN' if pressed else 'UP'}")
        print("SOCD-Ausgabe:", result)


print("NXK SOCD Live-Test gestartet.")
print("Drücke A, D, W oder S zum Testen.")
print("Drücke ESC zum Beenden.\n")

hook = keyboard.hook(on_key_event)

try:
    keyboard.wait("esc")
finally:
    keyboard.unhook(hook)
    socd.reset()
    print("\nSOCD-Test beendet.")
