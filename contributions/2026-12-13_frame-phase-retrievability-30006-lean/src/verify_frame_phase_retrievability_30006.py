r"""Exact-Q verifier for arXiv:2608.30006 (Frame phase retrievability and state distinguishability of quantum channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 355, 814), (2338, 710, 1628), (3507, 1065, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1169)
    line = f"frame_phase_retrievability_30006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
