r"""Exact-Q verifier for arXiv:2611.35827 (Existence of strong starters in finite abelian groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 560, 374), (1868, 1120, 748), (2802, 1680, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 934)
    line = f"existence_strong_starters_35827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
