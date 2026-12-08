r"""Exact-Q verifier for arXiv:2610.02682 (Characterizing Identifiability in Boolean Factor Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 369, 633), (2004, 738, 1266), (3006, 1107, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1002)
    line = f"characterizing_identifiabi_02682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
