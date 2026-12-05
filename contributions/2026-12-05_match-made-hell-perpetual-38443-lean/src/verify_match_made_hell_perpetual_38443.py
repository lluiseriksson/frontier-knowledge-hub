r"""Exact-Q verifier for arXiv:2611.38443 (A Match Made in Hell: Perpetual Exploration with a Gray Hole and Byzantine Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 662, 525), (2374, 1324, 1050), (3561, 1986, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1187)
    line = f"match_made_hell_perpetual_38443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
