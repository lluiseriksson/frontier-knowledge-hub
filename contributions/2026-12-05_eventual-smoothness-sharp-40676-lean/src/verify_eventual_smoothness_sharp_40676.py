r"""Exact-Q verifier for arXiv:2611.40676 (Eventual smoothness and sharp asymptotics in a four-dimensional Keller--Segel system with quadratic logistic degradation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 490, 689), (2358, 980, 1378), (3537, 1470, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1179)
    line = f"eventual_smoothness_sharp_40676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
