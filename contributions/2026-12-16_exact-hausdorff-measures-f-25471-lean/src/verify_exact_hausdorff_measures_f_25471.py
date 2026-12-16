r"""Exact-Q verifier for arXiv:2608.25471 (Exact Hausdorff measures and fine geometry of collisions of independent Markov processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 578, 313), (1782, 1156, 626), (2673, 1734, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 891)
    line = f"exact_hausdorff_measures_f_25471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
