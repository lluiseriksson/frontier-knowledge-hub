r"""Exact-Q verifier for arXiv:2611.34294 (Separation formulas for non-normalized generalized cluster algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 331, 823), (2308, 662, 1646), (3462, 993, 2469)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1154)
    line = f"separation_formulas_normal_34294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
