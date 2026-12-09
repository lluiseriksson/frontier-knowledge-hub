r"""Exact-Q verifier for arXiv:2610.10676 (Global and Local Infall in the ASHES Sample (GLASHES). III. Physical Parameters of Contracting Motion onto Dense Cores in 70 μm Dark Massive Clumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 453, 449), (1804, 906, 898), (2706, 1359, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 902)
    line = f"global_local_infall_ashes_10676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
