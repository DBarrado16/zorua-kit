Los exes de ChromElevator estan en la Pi (/home/doro/loot/ como bcopts.bin cifrado XOR).
Fuente original: https://github.com/xaitax/Chrome-App-Bound-Encryption-Decryption
Recompilado con VS2019+SDK 19041 (ofuscacion de strings, PE metadata).
Defender los detecta por comportamiento (syscall trampoline, COM IElevator) → evasion via Process Ghosting en dropbox.ps1.
