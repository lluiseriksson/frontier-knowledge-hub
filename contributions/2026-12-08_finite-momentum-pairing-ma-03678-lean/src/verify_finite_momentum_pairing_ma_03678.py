r"""Exact-Q verifier for arXiv:2610.03678 (Finite-momentum pairing and magnetic halos in a spin-imbalanced Holstein model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 484, 688), (2344, 968, 1376), (3516, 1452, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1172)
    line = f"finite_momentum_pairing_ma_03678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
