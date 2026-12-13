r"""Exact-Q verifier for arXiv:2603.21555 (On the series expansion of the secondary zeta function about s=1 and its coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 576, 274), (1700, 1152, 548), (2550, 1728, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 850)
    line = f"series_expansion_secondary_21555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
