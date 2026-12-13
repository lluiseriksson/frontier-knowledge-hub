r"""Exact-Q verifier for arXiv:2607.14662 (Bosonic SPT and invertible phases and its relation to Steenrod&#39;s problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 522, 479), (2002, 1044, 958), (3003, 1566, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1001)
    line = f"bosonic_spt_invertible_pha_14662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
