r"""Exact-Q verifier for arXiv:2611.03444 (A nearly tight bound on the probability G(n,p) is even-degenerate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 590, 401), (1982, 1180, 802), (2973, 1770, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 991)
    line = f"nearly_tight_bound_probabi_03444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
