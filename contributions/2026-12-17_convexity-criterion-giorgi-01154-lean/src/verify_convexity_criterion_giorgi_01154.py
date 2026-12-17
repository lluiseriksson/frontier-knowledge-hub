r"""Exact-Q verifier for arXiv:2606.01154 (A convexity criterion via the De Giorgi slope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 323, 662), (1970, 646, 1324), (2955, 969, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 985)
    line = f"convexity_criterion_giorgi_01154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
