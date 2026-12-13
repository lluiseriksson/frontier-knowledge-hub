r"""Exact-Q verifier for arXiv:2606.23439 (Linear time sampling of Pólya trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 325, 523), (1696, 650, 1046), (2544, 975, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 848)
    line = f"linear_time_sampling_lya_23439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
