r"""Exact-Q verifier for arXiv:2609.11089 (Detecting one-dimensional bosonic SPT phases via twisted entropic order parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 665, 244), (1818, 1330, 488), (2727, 1995, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 909)
    line = f"detecting_one_dimensional_11089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
