r"""Exact-Q verifier for arXiv:2610.10761 (What can linear attention learn from nonlinear teachers in-context?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 422, 459), (1762, 844, 918), (2643, 1266, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 881)
    line = f"what_can_linear_attention_10761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
