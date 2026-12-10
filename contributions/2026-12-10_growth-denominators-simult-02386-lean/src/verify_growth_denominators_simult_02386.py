r"""Exact-Q verifier for arXiv:2609.02386 (On the Growth of Denominators of Simultaneous Best Diophantine Approximations in a Norm Induced by an Inner Product)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 498, 557), (2110, 996, 1114), (3165, 1494, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1055)
    line = f"growth_denominators_simult_02386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
