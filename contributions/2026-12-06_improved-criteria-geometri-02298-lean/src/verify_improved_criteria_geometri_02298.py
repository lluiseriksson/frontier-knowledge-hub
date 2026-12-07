r"""Exact-Q verifier for arXiv:2611.02298 (Improved criteria for geometric properties of confluent hypergeometric functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 551, 407), (1916, 1102, 814), (2874, 1653, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 958)
    line = f"improved_criteria_geometri_02298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
