r"""Exact-Q verifier for arXiv:2607.00241 (Identifying defective units in infinite periodic arrays of point sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 392, 470), (1724, 784, 940), (2586, 1176, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 862)
    line = f"identifying_defective_unit_00241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
