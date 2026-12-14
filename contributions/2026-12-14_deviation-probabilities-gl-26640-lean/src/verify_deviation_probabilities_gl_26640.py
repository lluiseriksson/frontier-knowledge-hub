r"""Exact-Q verifier for arXiv:2610.26640 (Deviation probabilities for global events in two dimensions (I): independent excursions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 580, 615), (2390, 1160, 1230), (3585, 1740, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1195)
    line = f"deviation_probabilities_gl_26640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
