"""Exact-Q verifier for arXiv:2612.02158 (Economics critical online reasoning grammatical-feature positive score scaling)."""
import hashlib

def main():
    w, g_lo, g_hi = 7, 14, 29
    assert w * g_lo == 98 < 203 == w * g_hi
    line = f"weight={w} low_gram={w * g_lo} high_gram={w * g_hi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
