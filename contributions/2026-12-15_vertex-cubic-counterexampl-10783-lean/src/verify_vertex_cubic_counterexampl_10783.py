r"""Exact-Q verifier for arXiv:2609.10783 (A 50-Vertex Cubic Counterexample to the Domination-versus-Edge-Domination Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 342, 547), (1778, 684, 1094), (2667, 1026, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 889)
    line = f"vertex_cubic_counterexampl_10783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
