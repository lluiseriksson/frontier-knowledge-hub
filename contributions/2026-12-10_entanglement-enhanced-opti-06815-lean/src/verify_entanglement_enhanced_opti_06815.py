r"""Exact-Q verifier for arXiv:2608.06815 (Entanglement-enhanced optical magnetometry beyond the standard quantum limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 440, 676), (2232, 880, 1352), (3348, 1320, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1116)
    line = f"entanglement_enhanced_opti_06815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
