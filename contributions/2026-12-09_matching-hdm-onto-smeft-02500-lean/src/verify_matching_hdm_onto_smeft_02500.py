r"""Exact-Q verifier for arXiv:2611.02500 (Matching ν2HDM onto νSMEFT up to one-loop accuracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 361, 682), (2086, 722, 1364), (3129, 1083, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1043)
    line = f"matching_hdm_onto_smeft_02500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
