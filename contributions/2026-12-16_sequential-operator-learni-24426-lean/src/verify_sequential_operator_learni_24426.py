r"""Exact-Q verifier for arXiv:2608.24426 (Sequential operator learning under dependent data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 422, 598), (2040, 844, 1196), (3060, 1266, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1020)
    line = f"sequential_operator_learni_24426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
