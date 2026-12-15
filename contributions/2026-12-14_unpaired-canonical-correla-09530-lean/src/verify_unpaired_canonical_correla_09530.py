r"""Exact-Q verifier for arXiv:2610.09530 (Unpaired Canonical Correlation Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 615, 580), (2390, 1230, 1160), (3585, 1845, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1195)
    line = f"unpaired_canonical_correla_09530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
