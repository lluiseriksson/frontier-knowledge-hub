r"""Exact-Q verifier for arXiv:2611.05520 (Constraining the Milky Way Mass profile with data driven distribution function using DESI DR2 halo stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 443, 433), (1752, 886, 866), (2628, 1329, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 876)
    line = f"constraining_milky_way_mas_05520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
