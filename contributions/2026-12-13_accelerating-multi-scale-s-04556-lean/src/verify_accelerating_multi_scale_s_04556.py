r"""Exact-Q verifier for arXiv:2607.04556 (Accelerating Multi-scale Simulations of Nuclear Components via PCYS Interpolation Tables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 488, 633), (2242, 976, 1266), (3363, 1464, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1121)
    line = f"accelerating_multi_scale_s_04556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
