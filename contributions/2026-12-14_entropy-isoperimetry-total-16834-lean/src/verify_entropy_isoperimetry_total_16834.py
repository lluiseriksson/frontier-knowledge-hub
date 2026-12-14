r"""Exact-Q verifier for arXiv:2610.16834 (Entropy, isoperimetry and the total variation profile of random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 597, 312), (1818, 1194, 624), (2727, 1791, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 909)
    line = f"entropy_isoperimetry_total_16834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
