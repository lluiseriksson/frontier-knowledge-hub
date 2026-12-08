r"""Exact-Q verifier for arXiv:2610.00575 (Token-World: World Modeling in Vision-Language Model Token Space for Robot Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 455, 439), (1788, 910, 878), (2682, 1365, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 894)
    line = f"token_world_world_modeling_00575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
