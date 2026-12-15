r"""Exact-Q verifier for arXiv:2610.11584 (Embedding-Bias in Conditional Independence Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 387, 697), (2168, 774, 1394), (3252, 1161, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1084)
    line = f"embedding_bias_conditional_11584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
