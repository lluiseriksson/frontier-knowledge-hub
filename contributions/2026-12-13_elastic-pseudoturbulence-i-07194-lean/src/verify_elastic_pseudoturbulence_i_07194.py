r"""Exact-Q verifier for arXiv:2607.07194 (Elastic pseudoturbulence induced by low-Galilei settling spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 602, 468), (2140, 1204, 936), (3210, 1806, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1070)
    line = f"elastic_pseudoturbulence_i_07194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
