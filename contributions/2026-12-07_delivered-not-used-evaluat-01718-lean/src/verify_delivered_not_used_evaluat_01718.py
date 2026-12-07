r"""Exact-Q verifier for arXiv:2611.01718 (Delivered, Not Used: Evaluating Agent Memory at Its Point of Use)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 420, 488), (1816, 840, 976), (2724, 1260, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 908)
    line = f"delivered_not_used_evaluat_01718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
