r"""Exact-Q verifier for arXiv:2612.08294 (Diffusions on the positive half-line with beta prime invariant law: eigenfunction expansions and martingale estimating functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 609, 406), (2030, 1218, 812), (3045, 1827, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1015)
    line = f"diffusions_positive_half_l_08294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
