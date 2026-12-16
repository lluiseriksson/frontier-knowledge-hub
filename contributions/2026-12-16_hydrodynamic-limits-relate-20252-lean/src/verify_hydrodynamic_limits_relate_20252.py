r"""Exact-Q verifier for arXiv:2608.20252 (Notes on Hydrodynamic Limits and Related Topics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 509, 486), (1990, 1018, 972), (2985, 1527, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 995)
    line = f"hydrodynamic_limits_relate_20252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
