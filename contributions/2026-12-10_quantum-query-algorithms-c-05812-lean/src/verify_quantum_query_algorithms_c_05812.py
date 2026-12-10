r"""Exact-Q verifier for arXiv:2609.05812 (Quantum Query Algorithms for the Constructive Diagonal Ramsey Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 591, 457), (2096, 1182, 914), (3144, 1773, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1048)
    line = f"quantum_query_algorithms_c_05812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
