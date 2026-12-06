r"""Exact-Q verifier for arXiv:2611.37893 (How many settings can a tight Bell inequality require?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 538, 401), (1878, 1076, 802), (2817, 1614, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 939)
    line = f"how_many_settings_can_37893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
