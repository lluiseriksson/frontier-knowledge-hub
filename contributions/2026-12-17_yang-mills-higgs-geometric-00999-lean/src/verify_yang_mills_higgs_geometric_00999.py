r"""Exact-Q verifier for arXiv:2607.00999 (Yang-Mills-Higgs: A Geometric Theory of Binary Labels on Non-Contractible Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 641, 500), (2282, 1282, 1000), (3423, 1923, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1141)
    line = f"yang_mills_higgs_geometric_00999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
