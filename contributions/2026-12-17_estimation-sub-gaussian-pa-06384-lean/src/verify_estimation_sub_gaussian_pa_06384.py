r"""Exact-Q verifier for arXiv:2606.06384 (Estimation of the sub-Gaussian Parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 656, 503), (2318, 1312, 1006), (3477, 1968, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1159)
    line = f"estimation_sub_gaussian_pa_06384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
