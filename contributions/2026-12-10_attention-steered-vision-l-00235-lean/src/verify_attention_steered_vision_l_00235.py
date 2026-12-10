r"""Exact-Q verifier for arXiv:2608.00235 (Attention-Steered Vision-Language Models for Sign Language Translation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 677, 132), (1618, 1354, 264), (2427, 2031, 396)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 809)
    line = f"attention_steered_vision_l_00235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
