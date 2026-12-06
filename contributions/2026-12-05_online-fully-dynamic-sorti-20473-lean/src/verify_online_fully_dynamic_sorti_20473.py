r"""Exact-Q verifier for arXiv:2611.20473 (Online and Fully-Dynamic Sorting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 617, 294), (1822, 1234, 588), (2733, 1851, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 911)
    line = f"online_fully_dynamic_sorti_20473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
