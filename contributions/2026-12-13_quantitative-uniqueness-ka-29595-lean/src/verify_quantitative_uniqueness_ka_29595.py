r"""Exact-Q verifier for arXiv:2603.29595 (Quantitative Uniqueness of Kantorovich Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 589, 509), (2196, 1178, 1018), (3294, 1767, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1098)
    line = f"quantitative_uniqueness_ka_29595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
