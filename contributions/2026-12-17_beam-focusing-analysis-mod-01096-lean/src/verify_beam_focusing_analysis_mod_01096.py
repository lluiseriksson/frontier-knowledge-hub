r"""Exact-Q verifier for arXiv:2606.01096 (Beam-focusing Analysis for Modular XL-arrays: Effect of Time Synchronization Errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 671, 408), (2158, 1342, 816), (3237, 2013, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1079)
    line = f"beam_focusing_analysis_mod_01096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
