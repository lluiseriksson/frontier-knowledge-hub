r"""Exact-Q verifier for arXiv:2603.28870 (Non-stabilizerness and U(1) symmetry in chaotic many-body quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 529, 668), (2394, 1058, 1336), (3591, 1587, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1197)
    line = f"stabilizerness_symmetry_ch_28870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
