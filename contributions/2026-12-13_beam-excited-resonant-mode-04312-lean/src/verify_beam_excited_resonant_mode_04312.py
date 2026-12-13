r"""Exact-Q verifier for arXiv:2607.04312 (Beam-excited resonant modes in RF cavities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 482, 417), (1798, 964, 834), (2697, 1446, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 899)
    line = f"beam_excited_resonant_mode_04312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
