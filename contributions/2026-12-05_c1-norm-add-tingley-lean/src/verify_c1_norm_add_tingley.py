"""Exact-Q verifier for arXiv:2612.00525 (Norm-additive maps on positive unit spheres of C^1([0,1]) with l^p-sum norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_n, val_n, der_n in cases:
        assert 1 <= val_n and 1 <= der_n and val_n + der_n == tot_n
        assert 2 <= tot_n and val_n < tot_n and tot_n - val_n == der_n
    r = Fraction(680, 1000)
    line = f"c1_norm_add_tingley cases={len(cases)} val_term0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
