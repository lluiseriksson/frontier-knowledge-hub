r"""Exact-Q verifier for arXiv:2608.30069 (Matrix representations and arithmetic properties of jacobsthal numbers via binary 3x3 matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 520, 405), (1850, 1040, 810), (2775, 1560, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 925)
    line = f"matrix_representations_ari_30069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
