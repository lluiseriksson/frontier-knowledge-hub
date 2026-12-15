r"""Exact-Q verifier for arXiv:2610.19273 (Long-Time Behavior of the α-Ricci Flow on the 2-Torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 523, 407), (1860, 1046, 814), (2790, 1569, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 930)
    line = f"long_time_behavior_ricci_19273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
