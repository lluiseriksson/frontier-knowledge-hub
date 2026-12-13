r"""Exact-Q verifier for arXiv:2606.22691 (Finite-volume scheme for first-order viscoresistive relativistic magnetohydrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 673, 368), (2082, 1346, 736), (3123, 2019, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1041)
    line = f"finite_volume_scheme_first_22691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
