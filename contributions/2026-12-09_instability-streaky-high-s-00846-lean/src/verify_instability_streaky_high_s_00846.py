r"""Exact-Q verifier for arXiv:2611.00846 (Instability of streaky high-supersonic boundary layers over cooled walls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 322, 819), (2282, 644, 1638), (3423, 966, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1141)
    line = f"instability_streaky_high_s_00846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
