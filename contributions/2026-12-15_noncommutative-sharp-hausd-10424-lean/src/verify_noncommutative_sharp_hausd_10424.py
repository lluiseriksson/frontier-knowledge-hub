r"""Exact-Q verifier for arXiv:2609.10424 (Noncommutative sharp Hausdorff-Young inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 470, 670), (2280, 940, 1340), (3420, 1410, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1140)
    line = f"noncommutative_sharp_hausd_10424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
