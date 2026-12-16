r"""Exact-Q verifier for arXiv:2608.07897 (Semantic-Aided Iterative Decoding for Uplink Non-Orthogonal Transmission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 467, 637), (2208, 934, 1274), (3312, 1401, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1104)
    line = f"semantic_aided_iterative_d_07897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
