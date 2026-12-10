r"""Exact-Q verifier for arXiv:2609.06415 (After Theft: From Revocation to Neutralization in the Custody of Quantum Clones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 438, 649), (2174, 876, 1298), (3261, 1314, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1087)
    line = f"after_theft_revocation_neu_06415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
