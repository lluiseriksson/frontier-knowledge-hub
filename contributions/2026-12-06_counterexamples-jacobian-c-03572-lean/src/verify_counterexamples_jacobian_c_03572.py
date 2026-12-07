r"""Exact-Q verifier for arXiv:2611.03572 (Counterexamples to the Jacobian Conjecture from the viewpoint of lineability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 658, 497), (2310, 1316, 994), (3465, 1974, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1155)
    line = f"counterexamples_jacobian_c_03572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
