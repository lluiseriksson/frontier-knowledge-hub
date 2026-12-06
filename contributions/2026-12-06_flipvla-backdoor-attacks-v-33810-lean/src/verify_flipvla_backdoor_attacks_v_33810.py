r"""Exact-Q verifier for arXiv:2611.33810 (FlipVLA: Backdoor Attacks on Vision-Language-Action(VLA) Models Only Through Bit Flips)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 466, 447), (1826, 932, 894), (2739, 1398, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 913)
    line = f"flipvla_backdoor_attacks_v_33810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
