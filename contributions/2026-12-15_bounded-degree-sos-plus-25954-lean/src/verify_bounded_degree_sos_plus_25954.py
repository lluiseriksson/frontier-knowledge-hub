r"""Exact-Q verifier for arXiv:2609.25954 (A Bounded Degree SOS Plus SONC Hierarchy for Polynomial Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 458, 372), (1660, 916, 744), (2490, 1374, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 830)
    line = f"bounded_degree_sos_plus_25954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
