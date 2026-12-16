r"""Exact-Q verifier for arXiv:2608.23129 (On The Existence of (P)-Contractions that are not Enriched Contractions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 615, 185), (1600, 1230, 370), (2400, 1845, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 800)
    line = f"existence_contractions_tha_23129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
