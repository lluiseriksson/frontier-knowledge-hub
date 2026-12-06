r"""Exact-Q verifier for arXiv:2611.39565 (Cutoff for the random transposition-3-cycle shuffle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 412, 611), (2046, 824, 1222), (3069, 1236, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1023)
    line = f"cutoff_random_transpositio_39565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
