"""Exact-Q verifier for arXiv:2612.04021 (Quadratic vs linear last-layer interaction capacity excess)."""
import hashlib

def main():
    d = 32
    lin_p = d
    quad_p = d + d * (d + 1) // 2
    assert quad_p == 560 > lin_p and quad_p - lin_p == d * (d + 1) // 2 == 528
    line = f"d={d} lin={lin_p} quad={quad_p} interaction_terms={quad_p - lin_p}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
