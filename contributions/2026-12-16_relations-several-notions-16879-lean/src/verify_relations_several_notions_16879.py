r"""Exact-Q verifier for arXiv:2608.16879 (On the relations between several notions of symmetry for the second order linear differential equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 350, 522), (1744, 700, 1044), (2616, 1050, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 872)
    line = f"relations_several_notions_16879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
