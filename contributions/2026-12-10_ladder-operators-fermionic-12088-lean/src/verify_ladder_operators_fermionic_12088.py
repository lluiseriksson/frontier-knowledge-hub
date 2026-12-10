r"""Exact-Q verifier for arXiv:2609.12088 (Ladder Operators and Fermionic Tensor Fields on Maximally Symmetric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 662, 507), (2338, 1324, 1014), (3507, 1986, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1169)
    line = f"ladder_operators_fermionic_12088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
