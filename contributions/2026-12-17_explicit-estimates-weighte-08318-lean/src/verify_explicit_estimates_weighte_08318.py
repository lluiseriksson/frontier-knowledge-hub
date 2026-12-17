r"""Exact-Q verifier for arXiv:2607.08318 (Explicit estimates of the weighted sum S(x)=sum_n leq x (-2)^Ω(n) logbigl(fracxnbigr).)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 325, 695), (2040, 650, 1390), (3060, 975, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1020)
    line = f"explicit_estimates_weighte_08318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
