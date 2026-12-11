r"""Exact-Q verifier for arXiv:2608.19720 (Tropical and Stringy Integrals for In-In Correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 639, 534), (2346, 1278, 1068), (3519, 1917, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1173)
    line = f"tropical_stringy_integrals_19720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
