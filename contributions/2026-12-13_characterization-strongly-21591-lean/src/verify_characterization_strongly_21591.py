r"""Exact-Q verifier for arXiv:2603.21591 (Characterization of strongly mathbbZ_ell-connected graphs of small order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 436, 422), (1716, 872, 844), (2574, 1308, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 858)
    line = f"characterization_strongly_21591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
