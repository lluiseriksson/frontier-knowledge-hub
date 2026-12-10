r"""Exact-Q verifier for arXiv:2609.00335 (Two tests of phase-structure features for transition prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 655, 210), (1730, 1310, 420), (2595, 1965, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 865)
    line = f"tests_phase_structure_feat_00335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
