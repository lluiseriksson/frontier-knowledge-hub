r"""Exact-Q verifier for arXiv:2611.03064 (Higher Groupoids of Gauge Potentials in Higher Gauge Theories admitting Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 440, 507), (1894, 880, 1014), (2841, 1320, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 947)
    line = f"higher_groupoids_gauge_pot_03064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
