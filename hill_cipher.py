#!/usr/bin/env python3
"""hill_cipher - Hill cipher using 2x2 matrix."""
import sys
def encrypt(text, a, b, c, d):
    text = text.upper().replace(" ","")
    if len(text) % 2: text += "X"
    result = []
    for i in range(0, len(text), 2):
        x, y = ord(text[i])-65, ord(text[i+1])-65
        result.append(chr((a*x + b*y) % 26 + 65))
        result.append(chr((c*x + d*y) % 26 + 65))
    return "".join(result)
def mod_inverse(a, m):
    for i in range(1, m):
        if (a * i) % m == 1: return i
    return None
def decrypt(text, a, b, c, d):
    det = (a*d - b*c) % 26
    di = mod_inverse(det, 26)
    if di is None: raise ValueError("Matrix not invertible mod 26")
    ai, bi, ci, di2 = (d*di)%26, (-b*di)%26, (-c*di)%26, (a*di)%26
    return encrypt(text, ai, bi, ci, di2)
if __name__ == "__main__":
    if len(sys.argv) < 7: print("Usage: hill_cipher <encrypt|decrypt> <a> <b> <c> <d> <text>"); sys.exit(1)
    cmd = sys.argv[1]; a,b,c,d = int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
    text = " ".join(sys.argv[6:])
    print(encrypt(text, a, b, c, d) if cmd == "encrypt" else decrypt(text, a, b, c, d))
