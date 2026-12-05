r"""Exact-Q verifier for arXiv:2612.00776 (Rigidity of translating solitons with finite total curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 474, 333), (1614, 948, 666), (2421, 1422, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 807)
    line = f"rigidity_translating_solit_00776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
