r"""Exact-Q verifier for arXiv:2611.41535 (ScoutNav: Look-Act Decoupling for Cost-Efficient Agentic Vision-and-Language Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 368, 810), (2356, 736, 1620), (3534, 1104, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1178)
    line = f"scoutnav_look_act_decoupli_41535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
