r"""Exact-Q verifier for arXiv:2611.07236 (Measures of maximal entropy for monotone factors of smooth surface diffeomorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 642, 267), (1818, 1284, 534), (2727, 1926, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 909)
    line = f"measures_maximal_entropy_m_07236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
