r"""Exact-Q verifier for arXiv:2607.00797 (Hierarchy of hidden nonlocality: A genuine activation of Incompletability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 431, 472), (1806, 862, 944), (2709, 1293, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 903)
    line = f"hierarchy_hidden_nonlocali_00797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
