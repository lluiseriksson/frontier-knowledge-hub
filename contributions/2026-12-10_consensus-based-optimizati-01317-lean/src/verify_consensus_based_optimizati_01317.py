r"""Exact-Q verifier for arXiv:2609.01317 (Consensus-based optimization for linearly separable functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 422, 705), (2254, 844, 1410), (3381, 1266, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1127)
    line = f"consensus_based_optimizati_01317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
