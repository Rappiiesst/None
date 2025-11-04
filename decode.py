import base64, codecs, marshal, zlib, json, binascii, sys, re

def smart_decode(data):
    decoded = None
    try:
        # Base64
        decoded = base64.b64decode(data).decode('utf-8')
        print("[✓] Base64 decoded")
        return decoded
    except Exception:
        pass

    try:
        # Hex
        decoded = bytes.fromhex(data).decode('utf-8')
        print("[✓] Hex decoded")
        return decoded
    except Exception:
        pass

    try:
        # ROT13
        decoded = codecs.decode(data, 'rot_13')
        print("[✓] ROT13 decoded")
        return decoded
    except Exception:
        pass

    try:
        # Zlib
        decoded = zlib.decompress(base64.b64decode(data)).decode('utf-8')
        print("[✓] Zlib + Base64 decoded")
        return decoded
    except Exception:
        pass

    try:
        # Marshal
        decoded = marshal.loads(base64.b64decode(data))
        print("[✓] Marshal decoded (Python bytecode)")
        return decoded
    except Exception:
        pass

    try:
        # JSON
        decoded = json.loads(data)
        print("[✓] JSON decoded")
        return json.dumps(decoded, indent=4)
    except Exception:
        pass

    return None

if __name__ == "__main__":
    file_name = input("Enter encoded file name: ")
    with open(file_name, 'r', errors='ignore') as f:
        data = f.read().strip()

    result = smart_decode(data)
    if result:
        out_name = "decoded_output.txt"
        with open(out_name, "w", encoding="utf-8") as out:
            out.write(str(result))
        print(f"\n✅ Decoded successfully! Saved as {out_name}")
    else:
        print("\n❌ Could not detect encoding type.")
