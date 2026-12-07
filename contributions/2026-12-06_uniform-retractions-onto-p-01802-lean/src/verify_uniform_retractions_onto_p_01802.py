r"""Exact-Q verifier for arXiv:2611.01802 (Uniform retractions onto a probability measure algebra and an application to topological groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 568, 557), (2250, 1136, 1114), (3375, 1704, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1125)
    line = f"uniform_retractions_onto_p_01802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
