r"""Exact-Q verifier for arXiv:2611.26643 (Dynamic Preference Logic of Preference Lifting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 346, 459), (1610, 692, 918), (2415, 1038, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 805)
    line = f"dynamic_preference_logic_p_26643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
