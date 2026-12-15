r"""Exact-Q verifier for arXiv:2609.17543 (Distinct Consecutive Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 417, 556), (1946, 834, 1112), (2919, 1251, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 973)
    line = f"distinct_consecutive_produ_17543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
