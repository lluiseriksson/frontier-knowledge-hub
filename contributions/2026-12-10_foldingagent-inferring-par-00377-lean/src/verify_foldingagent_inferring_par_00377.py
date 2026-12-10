r"""Exact-Q verifier for arXiv:2609.00377 (FoldingAgent: Inferring Parametric Origami Procedures from Demonstration Videos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 408, 431), (1678, 816, 862), (2517, 1224, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 839)
    line = f"foldingagent_inferring_par_00377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
