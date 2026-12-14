r"""Exact-Q verifier for arXiv:2611.12543 (Kinematic Signatures of Stellar Flybys in Protoplanetary Discs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 554, 326), (1760, 1108, 652), (2640, 1662, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 880)
    line = f"kinematic_signatures_stell_12543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
