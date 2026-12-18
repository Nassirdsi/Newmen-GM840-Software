
import ctypes
from ctypes import wintypes

user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

WH_KEYBOARD_LL = 13

WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
WM_SYSKEYDOWN = 0x0104
WM_SYSKEYUP = 0x0105

LLKHF_INJECTED = 0x10
KEYEVENTF_KEYUP = 0x0002

ULONG_PTR = ctypes.c_size_t

VK_CODES = {
    0x41: "a",
    0x44: "d",
    0x57: "w",
    0x53: "s"
}

OPPOSING_PAIRS = [
    ("a", "d"),
    ("w", "s")
]

physical_keys = set()
output_keys = set()
press_order = {}
counter = 0


class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("vkCode", wintypes.DWORD),
        ("scanCode", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", wintypes.LONG),
        ("dy", wintypes.LONG),
        ("mouseData", wintypes.DWORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ULONG_PTR)
    ]


class HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", wintypes.DWORD),
        ("wParamL", wintypes.WORD),
        ("wParamH", wintypes.WORD)
    ]


class INPUTUNION(ctypes.Union):
    _fields_ = [
        ("mi", MOUSEINPUT),
        ("ki", KEYBDINPUT),
        ("hi", HARDWAREINPUT)
    ]


class INPUT(ctypes.Structure):
    _fields_ = [
        ("type", wintypes.DWORD),
        ("union", INPUTUNION)
    ]


HOOKPROC = ctypes.WINFUNCTYPE(
    ctypes.c_ssize_t,
    ctypes.c_int,
    ctypes.c_size_t,
    ctypes.c_ssize_t
)

kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
kernel32.GetModuleHandleW.restype = ctypes.c_void_p

user32.SetWindowsHookExW.argtypes = [
    ctypes.c_int,
    HOOKPROC,
    ctypes.c_void_p,
    wintypes.DWORD
]
user32.SetWindowsHookExW.restype = ctypes.c_void_p

user32.CallNextHookEx.argtypes = [
    ctypes.c_void_p,
    ctypes.c_int,
    ctypes.c_size_t,
    ctypes.c_ssize_t
]
user32.CallNextHookEx.restype = ctypes.c_ssize_t

user32.SendInput.argtypes = [
    wintypes.UINT,
    ctypes.POINTER(INPUT),
    ctypes.c_int
]
user32.SendInput.restype = wintypes.UINT

user32.UnhookWindowsHookEx.argtypes = [ctypes.c_void_p]
user32.UnhookWindowsHookEx.restype = wintypes.BOOL

user32.GetMessageW.argtypes = [
    ctypes.POINTER(wintypes.MSG),
    ctypes.c_void_p,
    wintypes.UINT,
    wintypes.UINT
]
user32.GetMessageW.restype = ctypes.c_int


def send_key(key, pressed):
    event = INPUT()
    event.type = 1

    event.union.ki = KEYBDINPUT(
        wVk=ord(key.upper()),
        wScan=0,
        dwFlags=0 if pressed else KEYEVENTF_KEYUP,
        time=0,
        dwExtraInfo=0
    )

    result = user32.SendInput(
        1,
        ctypes.byref(event),
        ctypes.sizeof(INPUT)
    )

    if result != 1:
        error = ctypes.get_last_error()
        print(f"SendInput-Fehler: {error}")
        return False

    return True


def update_output():
    desired = set(physical_keys)

    for first, second in OPPOSING_PAIRS:
        if first in physical_keys and second in physical_keys:
            if press_order[first] < press_order[second]:
                desired.discard(first)
            else:
                desired.discard(second)

    released = output_keys - desired
    pressed = desired - output_keys

    for key in released:
        if send_key(key, False):
            print(f"AUSGABE LOS: {key.upper()}")

    for key in pressed:
        if send_key(key, True):
            print(f"AUSGABE GEDRÜCKT: {key.upper()}")

    output_keys.clear()
    output_keys.update(desired)


def keyboard_callback(n_code, w_param, l_param):
    global counter

    if n_code >= 0:
        data = ctypes.cast(
            l_param,
            ctypes.POINTER(KBDLLHOOKSTRUCT)
        ).contents

        if data.flags & LLKHF_INJECTED:
            return user32.CallNextHookEx(
                None, n_code, w_param, l_param
            )

        if data.vkCode == 0x1B and w_param in (
            WM_KEYDOWN, WM_SYSKEYDOWN
        ):
            user32.PostQuitMessage(0)

        key = VK_CODES.get(data.vkCode)

        if key:
            if w_param in (WM_KEYDOWN, WM_SYSKEYDOWN):
                if key not in physical_keys:
                    counter += 1
                    physical_keys.add(key)
                    press_order[key] = counter
                    print(f"PHYSISCH GEDRÜCKT: {key.upper()}")
                    update_output()

                return 1

            if w_param in (WM_KEYUP, WM_SYSKEYUP):
                physical_keys.discard(key)
                press_order.pop(key, None)
                print(f"PHYSISCH LOSGELASSEN: {key.upper()}")
                update_output()

                return 1

    return user32.CallNextHookEx(
        None, n_code, w_param, l_param
    )


callback = HOOKPROC(keyboard_callback)


def main():
    print("INPUT-GROESSE:", ctypes.sizeof(INPUT))

    hook = user32.SetWindowsHookExW(
        WH_KEYBOARD_LL,
        callback,
        kernel32.GetModuleHandleW(None),
        0
    )

    if not hook:
        error = ctypes.get_last_error()
        print("Hook-Fehler:", error)
        print(ctypes.FormatError(error))
        return

    print("NXK SOCD TEST AKTIV")
    print("A/D und W/S: Last Input Priority")
    print("ESC beendet den Test.")
    print("Teste in Notepad.\n")

    message = wintypes.MSG()

    try:
        while True:
            result = user32.GetMessageW(
                ctypes.byref(message), None, 0, 0
            )

            if result <= 0:
                break

            user32.TranslateMessage(ctypes.byref(message))
            user32.DispatchMessageW(ctypes.byref(message))

    finally:
        for key in list(output_keys):
            send_key(key, False)

        output_keys.clear()
        physical_keys.clear()
        press_order.clear()

        user32.UnhookWindowsHookEx(hook)
        print("\nSOCD beendet. Ausgabetasten freigegeben.")


if __name__ == "__main__":
    main()
