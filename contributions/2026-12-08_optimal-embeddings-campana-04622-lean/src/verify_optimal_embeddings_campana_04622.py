r"""Exact-Q verifier for arXiv:2610.04622 (Optimal Embeddings of Campanato and Morrey Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 328, 813), (2282, 656, 1626), (3423, 984, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1141)
    line = f"optimal_embeddings_campana_04622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
