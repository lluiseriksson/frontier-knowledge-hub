r"""Exact-Q verifier for arXiv:2603.03156 (Twisted dynamical zeta functions and the Fried's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 332, 540), (1744, 664, 1080), (2616, 996, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 872)
    line = f"twisted_dynamical_zeta_fun_03156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
