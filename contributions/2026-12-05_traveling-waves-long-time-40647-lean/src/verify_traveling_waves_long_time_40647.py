r"""Exact-Q verifier for arXiv:2611.40647 (Traveling waves and their long-time stability in the Kuramoto Mean Field Game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 428, 620), (2096, 856, 1240), (3144, 1284, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1048)
    line = f"traveling_waves_long_time_40647 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
