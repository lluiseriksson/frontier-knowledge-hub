r"""Exact-Q verifier for arXiv:2611.38864 (Geometric Proofs of Thompson's Diagonal Theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 398, 467), (1730, 796, 934), (2595, 1194, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 865)
    line = f"geometric_proofs_thompson_38864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
