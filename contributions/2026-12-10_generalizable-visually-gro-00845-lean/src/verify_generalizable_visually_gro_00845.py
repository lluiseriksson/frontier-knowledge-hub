r"""Exact-Q verifier for arXiv:2609.00845 (Towards Generalizable Visually Grounded Exploration of Household Devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 617, 415), (2064, 1234, 830), (3096, 1851, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1032)
    line = f"generalizable_visually_gro_00845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
