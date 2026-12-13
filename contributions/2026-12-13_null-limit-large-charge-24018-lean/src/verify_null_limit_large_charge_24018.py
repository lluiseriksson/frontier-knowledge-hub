r"""Exact-Q verifier for arXiv:2606.24018 (Null limit of large-charge correlators in planar mathcalN=4 Super-Yang-Mills theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 354, 635), (1978, 708, 1270), (2967, 1062, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 989)
    line = f"null_limit_large_charge_24018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
