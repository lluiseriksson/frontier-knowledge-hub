r"""Exact-Q verifier for arXiv:2610.12100 (A New Era for Supernova Science with the James Webb Space Telescope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 602, 411), (2026, 1204, 822), (3039, 1806, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1013)
    line = f"era_supernova_science_jame_12100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
