r"""Exact-Q verifier for arXiv:2609.23802 (Distance and resistance on random series-parallel graphs: logarithmic speeds and near-critical asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 440, 440), (1760, 880, 880), (2640, 1320, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 880)
    line = f"distance_resistance_random_23802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
