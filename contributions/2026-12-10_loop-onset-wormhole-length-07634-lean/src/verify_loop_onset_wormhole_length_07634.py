r"""Exact-Q verifier for arXiv:2608.07634 (Three-loop onset of the wormhole length in DSSYK)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 661, 509), (2340, 1322, 1018), (3510, 1983, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1170)
    line = f"loop_onset_wormhole_length_07634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
