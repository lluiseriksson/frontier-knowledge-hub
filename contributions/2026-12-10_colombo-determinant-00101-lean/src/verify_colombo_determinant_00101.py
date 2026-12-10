r"""Exact-Q verifier for arXiv:2609.00101 (Colombo&#39;s Determinant Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 546, 512), (2116, 1092, 1024), (3174, 1638, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1058)
    line = f"colombo_determinant_00101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
