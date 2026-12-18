
import ctypes
from ctypes import wintypes

user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

WH_KEYBOARD_LL = 13

WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
WM_SYSKEYDOWN = 0x0104
WM_SYSKEYUP = 0x0105

VK_CODES = {
    0x41: "A",
    0x44: "D",
    0x57: "W",
    0x53: "S",
    0x1B: "ESC"
}

pressed_keys = set()


class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [
        ("vkCode", wintypes.DWORD),
        ("scanCode", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.c_void_p)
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

user32.UnhookWindowsHookEx.argtypes = [ctypes.c_void_p]
user32.UnhookWindowsHookEx.restype = wintypes.BOOL

user32.GetMessageW.argtypes = [
    ctypes.POINTER(wintypes.MSG),
    ctypes.c_void_p,
    wintypes.UINT,
    wintypes.UINT
]
user32.GetMessageW.restype = ctypes.c_int


def keyboard_callback(n_code, w_param, l_param):
    if n_code >= 0:
        data = ctypes.cast(
            l_param,
            ctypes.POINTER(KBDLLHOOKSTRUCT)
        ).contents

        key = VK_CODES.get(data.vkCode)

        if key:
            if w_param in (WM_KEYDOWN, WM_SYSKEYDOWN):
                if key not in pressed_keys:
                    pressed_keys.add(key)
                    print(f"GEDRÜCKT: {key}")

                    if {"A", "D"}.issubset(pressed_keys):
                        print("A + D gleichzeitig")

                    if {"W", "S"}.issubset(pressed_keys):
                        print("W + S gleichzeitig")

                if key == "ESC":
                    user32.PostQuitMessage(0)

            elif w_param in (WM_KEYUP, WM_SYSKEYUP):
                if key in pressed_keys:
                    pressed_keys.remove(key)
                    print(f"LOS: {key}")

    return user32.CallNextHookEx(
        None, n_code, w_param, l_param
    )


callback = HOOKPROC(keyboard_callback)


def main():
    module_handle = kernel32.GetModuleHandleW(None)

    ctypes.set_last_error(0)

    hook = user32.SetWindowsHookExW(
        WH_KEYBOARD_LL,
        callback,
        module_handle,
        0
    )

    if not hook:
        error = ctypes.get_last_error()
        print("Windows-Hook konnte nicht gestartet werden.")
        print(f"Windows-Fehlercode: {error}")
        print(ctypes.FormatError(error))
        return

    print("NXK Windows Hook gestartet.")
    print("Teste A, D, W und S gleichzeitig.")
    print("ESC beendet den Test.")
    print("Alle Tasteneingaben bleiben unverändert.\n")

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
        user32.UnhookWindowsHookEx(hook)
        pressed_keys.clear()
        print("\nHook beendet.")


if __name__ == "__main__":
    main()
