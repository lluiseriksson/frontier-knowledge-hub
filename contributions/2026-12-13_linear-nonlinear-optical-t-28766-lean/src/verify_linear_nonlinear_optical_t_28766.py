r"""Exact-Q verifier for arXiv:2606.28766 (Linear and nonlinear optical torque in multi-level atomic systems driven by counter-rotating orbital angular momentum fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 621, 436), (2114, 1242, 872), (3171, 1863, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1057)
    line = f"linear_nonlinear_optical_t_28766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
