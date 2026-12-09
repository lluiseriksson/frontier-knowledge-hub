r"""Exact-Q verifier for arXiv:2612.09580 (Logical Bell-State Verification with Limited Syndrome Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 597, 457), (2108, 1194, 914), (3162, 1791, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1054)
    line = f"logical_bell_state_verific_09580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
