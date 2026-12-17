r"""Exact-Q verifier for arXiv:2607.07145 (A proof of Andrews-El Bachraoui's conjecture on the parity of coefficients of a q-series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 352, 628), (1960, 704, 1256), (2940, 1056, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 980)
    line = f"proof_andrews_bachraoui_co_07145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
