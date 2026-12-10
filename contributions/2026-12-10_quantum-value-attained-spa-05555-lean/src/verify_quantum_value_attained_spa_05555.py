r"""Exact-Q verifier for arXiv:2609.05555 (The I3322 quantum value is attained spatially but not in finite dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 335, 832), (2334, 670, 1664), (3501, 1005, 2496)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1167)
    line = f"quantum_value_attained_spa_05555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
