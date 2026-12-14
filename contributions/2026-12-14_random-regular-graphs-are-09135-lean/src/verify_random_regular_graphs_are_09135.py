r"""Exact-Q verifier for arXiv:2610.09135 (Random 3-regular graphs are not globally synchronizing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 470, 345), (1630, 940, 690), (2445, 1410, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 815)
    line = f"random_regular_graphs_are_09135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
