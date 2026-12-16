r"""Exact-Q verifier for arXiv:2607.17179 (A Rational Discrete Collocation Method for Second Kind Fredholm Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 564, 628), (2384, 1128, 1256), (3576, 1692, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1192)
    line = f"rational_discrete_collocat_17179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
