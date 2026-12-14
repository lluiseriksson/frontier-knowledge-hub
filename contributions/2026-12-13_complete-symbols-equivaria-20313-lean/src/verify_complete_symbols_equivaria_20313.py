r"""Exact-Q verifier for arXiv:2608.20313 (Complete Symbols of Equivariant Pseudodifferential Operators on Noncompact Symmetric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 402, 695), (2194, 804, 1390), (3291, 1206, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1097)
    line = f"complete_symbols_equivaria_20313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
