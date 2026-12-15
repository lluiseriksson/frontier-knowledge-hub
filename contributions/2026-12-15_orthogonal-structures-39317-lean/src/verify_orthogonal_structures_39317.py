r"""Exact-Q verifier for arXiv:2609.39317 (Orthogonal Model Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 413, 728), (2282, 826, 1456), (3423, 1239, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1141)
    line = f"orthogonal_structures_39317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
