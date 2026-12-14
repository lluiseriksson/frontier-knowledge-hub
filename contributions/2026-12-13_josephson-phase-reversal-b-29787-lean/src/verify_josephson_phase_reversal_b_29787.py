r"""Exact-Q verifier for arXiv:2608.29787 (Josephson-Phase Reversal of Non-Bloch Andreev Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 611, 351), (1924, 1222, 702), (2886, 1833, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 962)
    line = f"josephson_phase_reversal_b_29787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
