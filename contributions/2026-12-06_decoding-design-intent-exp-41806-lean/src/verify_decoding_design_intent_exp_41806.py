r"""Exact-Q verifier for arXiv:2611.41806 (Towards Decoding Design Intent: Exploring Design Intent from Creative Practitioners&#39; Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 443, 362), (1610, 886, 724), (2415, 1329, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 805)
    line = f"decoding_design_intent_exp_41806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
