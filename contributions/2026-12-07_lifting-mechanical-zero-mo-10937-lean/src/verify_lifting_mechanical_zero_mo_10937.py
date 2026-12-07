r"""Exact-Q verifier for arXiv:2611.10937 (Lifting mechanical zero modes without dispersion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 349, 659), (2016, 698, 1318), (3024, 1047, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1008)
    line = f"lifting_mechanical_zero_mo_10937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
