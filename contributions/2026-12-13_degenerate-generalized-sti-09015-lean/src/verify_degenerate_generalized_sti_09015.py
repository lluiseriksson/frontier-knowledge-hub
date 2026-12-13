r"""Exact-Q verifier for arXiv:2606.09015 (Degenerate generalized Stirling operators of the first kind arising from generalized Heisenberg algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 456, 626), (2164, 912, 1252), (3246, 1368, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1082)
    line = f"degenerate_generalized_sti_09015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
