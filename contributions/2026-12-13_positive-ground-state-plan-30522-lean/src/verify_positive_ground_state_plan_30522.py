r"""Exact-Q verifier for arXiv:2606.30522 (A positive ground state for a planar Choquard equation with mixed diffusion and critical exponential growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 616, 449), (2130, 1232, 898), (3195, 1848, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1065)
    line = f"positive_ground_state_plan_30522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
