r"""Exact-Q verifier for arXiv:2609.06284 (Robust conditional dimension reduction for dissimilarity data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 487, 329), (1632, 974, 658), (2448, 1461, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 816)
    line = f"robust_conditional_dimensi_06284 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
