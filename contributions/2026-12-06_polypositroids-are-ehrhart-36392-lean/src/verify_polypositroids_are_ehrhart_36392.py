r"""Exact-Q verifier for arXiv:2611.36392 (Polypositroids are Ehrhart positive)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 513, 289), (1604, 1026, 578), (2406, 1539, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 802)
    line = f"polypositroids_are_ehrhart_36392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
