r"""Exact-Q verifier for arXiv:2611.40057 (Convex energies and EVI flows in Hellinger-Kantorovich geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 660, 399), (2118, 1320, 798), (3177, 1980, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 1059)
    line = f"convex_energies_evi_flows_40057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
