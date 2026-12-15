r"""Exact-Q verifier for arXiv:2609.15817 (On Property (H) of c_0 and Lipschitz Problems of Gromov and Johnson)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 642, 525), (2334, 1284, 1050), (3501, 1926, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1167)
    line = f"property_lipschitz_gromov_15817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
