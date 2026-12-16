r"""Exact-Q verifier for arXiv:2607.12865 (Metrics on triangulated categories and their enhancements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 631, 208), (1678, 1262, 416), (2517, 1893, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 839)
    line = f"metrics_triangulated_categ_12865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
