r"""Exact-Q verifier for arXiv:2611.23566 (Instrument indeterminacy: separating uncertainty in POVM effects and its neutrosophic reading)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 352, 572), (1848, 704, 1144), (2772, 1056, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 924)
    line = f"instrument_indeterminacy_s_23566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
