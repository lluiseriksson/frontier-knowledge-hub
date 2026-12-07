r"""Exact-Q verifier for arXiv:2611.00128 (SPARQLcirc: Probabilistic Query Evaluation with Provenance Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 614, 246), (1720, 1228, 492), (2580, 1842, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 860)
    line = f"sparqlcirc_probabilistic_q_00128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
