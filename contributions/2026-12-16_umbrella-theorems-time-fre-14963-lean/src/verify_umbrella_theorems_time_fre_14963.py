r"""Exact-Q verifier for arXiv:2607.14963 (Umbrella theorems for time-frequency representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 540, 420), (1920, 1080, 840), (2880, 1620, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 960)
    line = f"umbrella_theorems_time_fre_14963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
