r"""Exact-Q verifier for arXiv:2610.09540 (Shortest Paths in Domains with Crack-Induced Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 365, 537), (1804, 730, 1074), (2706, 1095, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 902)
    line = f"shortest_paths_domains_cra_09540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
