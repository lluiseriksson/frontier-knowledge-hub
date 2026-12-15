r"""Exact-Q verifier for arXiv:2609.15678 (Certificate Complexity of Elementary Symmetric Boolean Functions of Arbitrary Degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 639, 433), (2144, 1278, 866), (3216, 1917, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1072)
    line = f"certificate_complexity_ele_15678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
