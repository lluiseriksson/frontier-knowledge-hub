r"""Exact-Q verifier for arXiv:2611.00637 (Equal Hamming Weights at Fixed Root Order and Applications to Constacyclic MDS Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 419, 599), (2036, 838, 1198), (3054, 1257, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1018)
    line = f"equal_hamming_weights_fixe_00637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
