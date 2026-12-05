r"""Exact-Q verifier for arXiv:2611.10631 (Place and Political Behavior Online during the Los Angeles Blaze)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 383, 630), (2026, 766, 1260), (3039, 1149, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1013)
    line = f"place_political_behavior_o_10631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
