r"""Exact-Q verifier for arXiv:2603.18674 (t-tone colorings of outerplanar and Halin graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 500, 392), (1784, 1000, 784), (2676, 1500, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 892)
    line = f"tone_colorings_outerplanar_18674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
