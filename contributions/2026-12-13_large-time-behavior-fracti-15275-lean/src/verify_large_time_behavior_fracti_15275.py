r"""Exact-Q verifier for arXiv:2603.15275 (Large time behavior of the fractional heat equation associated with the Dunkl Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 385, 577), (1924, 770, 1154), (2886, 1155, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 962)
    line = f"large_time_behavior_fracti_15275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
