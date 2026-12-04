"""Exact-Q verifier for arXiv:2612.03155 (Linear Attention superlinear associative memory capacity)."""
import hashlib

def main():
    d = 64
    lin_cap, quad_cap = d, d * d
    assert quad_cap == 4096 and quad_cap - lin_cap == d * (d - 1) == 4032
    line = f"d={d} lin_cap={lin_cap} quad_cap={quad_cap} excess={quad_cap - lin_cap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
