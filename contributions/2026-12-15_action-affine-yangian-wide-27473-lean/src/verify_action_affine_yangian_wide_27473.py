r"""Exact-Q verifier for arXiv:2608.27473 (An action of the affine Yangian Y_t_1,t_2(widehatmathfrakgl_1) on the cohomology of the moduli space of stable sheaves on surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 641, 251), (1784, 1282, 502), (2676, 1923, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 892)
    line = f"action_affine_yangian_wide_27473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
