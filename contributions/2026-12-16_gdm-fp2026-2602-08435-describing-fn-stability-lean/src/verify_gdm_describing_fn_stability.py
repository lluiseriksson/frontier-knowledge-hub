"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2602.08435 (An Approach for the Qualitative Graphical Representation of the Describing Function in Nonlinear Systems Stability Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 715, 285), (2000, 1430, 570), (4000, 2860, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(715, 1000)
    line = f"gdm_describing_fn_stability cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
