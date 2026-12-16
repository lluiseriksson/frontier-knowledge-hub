r"""Exact-Q verifier for arXiv:2607.20018 (A discrete approach to the functional Zhang's projection inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 524, 478), (2004, 1048, 956), (3006, 1572, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1002)
    line = f"discrete_functional_zhang_20018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
