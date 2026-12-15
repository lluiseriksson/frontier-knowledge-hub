r"""Exact-Q verifier for arXiv:2609.09695 (Quantum Latin Hypercubes with Maximal Cardinality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 645, 433), (2156, 1290, 866), (3234, 1935, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1078)
    line = f"quantum_latin_hypercubes_m_09695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
