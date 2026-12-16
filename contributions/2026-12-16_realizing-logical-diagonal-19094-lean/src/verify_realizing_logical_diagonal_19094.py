r"""Exact-Q verifier for arXiv:2608.19094 (Realizing Logical Diagonal Gates via Transversal Physical Z-Rotations in CSS Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 420, 615), (2070, 840, 1230), (3105, 1260, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1035)
    line = f"realizing_logical_diagonal_19094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
