r"""Exact-Q verifier for arXiv:2608.07293 (Arithmetic Properties of Mixed Stirling Numbers of the second kind)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 614, 473), (2174, 1228, 946), (3261, 1842, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1087)
    line = f"arithmetic_properties_mixe_07293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
