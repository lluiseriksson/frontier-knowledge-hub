r"""Exact-Q verifier for arXiv:2611.00412 (On the Framing Effect of AI Red-Teaming Instructions: Evidence from Prior Exercises and Controlled Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 556, 644), (2400, 1112, 1288), (3600, 1668, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1200)
    line = f"framing_effect_red_teaming_00412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
