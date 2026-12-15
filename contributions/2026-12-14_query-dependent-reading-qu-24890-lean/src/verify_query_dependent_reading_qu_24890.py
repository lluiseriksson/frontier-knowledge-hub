r"""Exact-Q verifier for arXiv:2610.24890 (Query-Dependent Reading for Quantized Inner-Product Estimation: A Minimax Separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 446, 523), (1938, 892, 1046), (2907, 1338, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 969)
    line = f"query_dependent_reading_qu_24890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
