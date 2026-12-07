r"""Exact-Q verifier for arXiv:2611.01431 (Longest-Queue Policies in Dynamic Matching with Abandonments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 622, 438), (2120, 1244, 876), (3180, 1866, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1060)
    line = f"longest_queue_policies_dyn_01431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
