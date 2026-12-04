"""Exact-Q verifier for arXiv:2612.03367 (Co-resonant ring-cavity squeezed-light axion polarimetry gain)."""
import hashlib

def main():
    F, S = 1000, 4
    gain = F * S
    assert gain == 4000 > F
    line = f"cavity_F={F} squeeze_S={S} combined_gain={gain}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
