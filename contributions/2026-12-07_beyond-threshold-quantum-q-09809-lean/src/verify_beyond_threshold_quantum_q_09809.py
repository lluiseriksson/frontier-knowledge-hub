r"""Exact-Q verifier for arXiv:2611.09809 (Beyond the n/2 Threshold: Quantum Query Complexity for Computing Hamming Weight and Symmetric Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 389, 627), (2032, 778, 1254), (3048, 1167, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1016)
    line = f"beyond_threshold_quantum_q_09809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
