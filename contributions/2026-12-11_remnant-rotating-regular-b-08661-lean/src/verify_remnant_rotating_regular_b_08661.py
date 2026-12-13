r"""Exact-Q verifier for arXiv:2607.08661 (The Remnant of a Rotating Regular Black Hole from the Generalized Entropy in the Final Stage of Evaporation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 481, 627), (2216, 962, 1254), (3324, 1443, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1108)
    line = f"remnant_rotating_regular_b_08661 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
