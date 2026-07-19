import os
import ctypes

audio = None

def init_audio():
    global audio

    if audio is not None:
        return

    dll_dir = os.path.join(os.path.dirname(__file__), "lib")

    if hasattr(os, "add_dll_directory"):
        os.add_dll_directory(dll_dir)

    ctypes.WinDLL(os.path.join(dll_dir, "SDL2.dll"))
    ctypes.WinDLL(os.path.join(dll_dir, "sm64.dll"))

    audio = ctypes.WinDLL(os.path.join(dll_dir, "audio.dll"))

    audio.Audio_Init.restype = ctypes.c_int
    audio.Audio_SetVolume.argtypes = [ctypes.c_float]
    audio.Audio_Shutdown.restype = None

    if audio.Audio_Init():
        audio.Audio_SetVolume(ctypes.c_float(1.0))
        print("libsm64 audio iniciado.")
    else:
        print("No se pudo iniciar el audio.")

def shutdown_audio():
    global audio

    if audio is not None:
        audio.Audio_Shutdown()
        audio = None