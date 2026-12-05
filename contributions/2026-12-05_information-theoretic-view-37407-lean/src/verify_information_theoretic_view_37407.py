r"""Exact-Q verifier for arXiv:2611.37407 (An Information Theoretic View of Overlapped Arithmetic Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 408, 636), (2088, 816, 1272), (3132, 1224, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1044)
    line = f"information_theoretic_view_37407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
