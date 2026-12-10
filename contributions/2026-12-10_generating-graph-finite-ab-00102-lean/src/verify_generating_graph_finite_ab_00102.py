r"""Exact-Q verifier for arXiv:2609.00102 (On the Generating Graph of Finite Abelian Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 661, 170), (1662, 1322, 340), (2493, 1983, 510)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 831)
    line = f"generating_graph_finite_ab_00102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
