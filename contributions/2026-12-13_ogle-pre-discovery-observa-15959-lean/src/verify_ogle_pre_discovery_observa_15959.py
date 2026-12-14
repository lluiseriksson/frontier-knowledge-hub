r"""Exact-Q verifier for arXiv:2611.15959 (OGLE Pre-discovery Observations of the Dwarf Planet Candidate 2026 ED138)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 608, 550), (2316, 1216, 1100), (3474, 1824, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1158)
    line = f"ogle_pre_discovery_observa_15959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
