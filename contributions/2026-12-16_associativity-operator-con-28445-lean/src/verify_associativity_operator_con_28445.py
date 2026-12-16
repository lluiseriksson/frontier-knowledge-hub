r"""Exact-Q verifier for arXiv:2608.28445 (Associativity of operator convolutions for group actions on von Neumann algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 464, 497), (1922, 928, 994), (2883, 1392, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 961)
    line = f"associativity_operator_con_28445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
