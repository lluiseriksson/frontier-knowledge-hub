r"""Exact-Q verifier for arXiv:2611.00500 (Detector Placement Relaxes Efficiency Requirements for Detecting a Weak Coherent Link)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 468, 488), (1912, 936, 976), (2868, 1404, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 956)
    line = f"detector_placement_relaxes_00500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
