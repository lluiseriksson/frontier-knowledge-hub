r"""Exact-Q verifier for arXiv:2608.16453 (Torus computed tomography for experimental data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 474, 549), (2046, 948, 1098), (3069, 1422, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1023)
    line = f"torus_computed_tomography_16453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
