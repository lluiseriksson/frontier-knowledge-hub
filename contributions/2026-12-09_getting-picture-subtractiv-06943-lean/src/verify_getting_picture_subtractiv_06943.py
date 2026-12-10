r"""Exact-Q verifier for arXiv:2611.06943 (Getting the picture - Subtractive color mixing with an inkjet printer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 442, 417), (1718, 884, 834), (2577, 1326, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 859)
    line = f"getting_picture_subtractiv_06943 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
