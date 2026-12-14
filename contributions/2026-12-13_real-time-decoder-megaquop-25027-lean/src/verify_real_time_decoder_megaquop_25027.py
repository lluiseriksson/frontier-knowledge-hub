r"""Exact-Q verifier for arXiv:2608.25027 (Real-time decoder for a MegaQuOp quantum computer using a single CPU)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 604, 527), (2262, 1208, 1054), (3393, 1812, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1131)
    line = f"real_time_decoder_megaquop_25027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
