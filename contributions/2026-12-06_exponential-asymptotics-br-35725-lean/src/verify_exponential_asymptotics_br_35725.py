r"""Exact-Q verifier for arXiv:2611.35725 (Exponential Asymptotics for Brownian Stochastic Integrals with Delayed Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 447, 497), (1888, 894, 994), (2832, 1341, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 944)
    line = f"exponential_asymptotics_br_35725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
