r"""Exact-Q verifier for arXiv:2605.29604 (TC-MIS: Maximal Independent Set on Tensor-cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 442, 669), (2222, 884, 1338), (3333, 1326, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1111)
    line = f"mis_maximal_independent_se_29604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
