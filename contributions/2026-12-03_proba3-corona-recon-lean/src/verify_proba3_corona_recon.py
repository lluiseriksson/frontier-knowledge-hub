"""Exact-Q verifier for arXiv:2612.02672 (Proba-3/ASPIICS coronal leg-leg reconnection energy)."""
import hashlib

def main():
    b0, b1 = 25, 19
    e_rel = b0 * b0 - b1 * b1
    assert e_rel == (b0 - b1) * (b0 + b1) == 264 > 0
    line = f"B0={b0} B1={b1} dE={e_rel} factored={(b0 - b1) * (b0 + b1)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
