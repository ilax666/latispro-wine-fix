# LatisPro Wine / Linux Fix

Ever tried running LatisPro (software used in schools to analyze experimental data) on Linux ? <br>
Then you've probably tried using Wine (or a derivative) and encountered a memory access violation error, just before the app opens. <br>
This was irritating me, as I've got Linux on my school laptop and did not want to surrender to proprietary software. <br>
So I did a bit of investigation, and I found that a small binary patch fixes everything ! <br>

> [!NOTE]
> This fix was made for and only tested on LatisPro 5.0.5.30 !

## The issue
LatisPro displays its splash screen before crashing with:

`Exception EAccessViolation in module LatisPro.exe at 00000000.`

The application fails to resolve several SetupAPI functions under Wine, unloads the entire library, clears its function pointers, and subsequently calls a null pointer during USB device detection.

## The fix

The patch changes six bytes in the executable to retain the successfully resolved SetupAPI functions.

- **File offset:** `0x61B1D3`
- **Original bytes:** `80 7D FF 00 75 05`
- **Patched bytes:** `C6 45 FF 01 EB 05`

I've also included a small poc script made in Python ! (for readability, trust me I hate Python)

## Testing Conditions

My setup when testing and using LatisPro was this:

- LatisPro 5.0.5.30
- Fedora Linux
- Bottles 67.11
- Soda 11.0-10
