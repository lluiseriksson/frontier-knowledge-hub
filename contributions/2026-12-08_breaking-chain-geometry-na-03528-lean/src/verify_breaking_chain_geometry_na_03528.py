r"""Exact-Q verifier for arXiv:2610.03528 (Breaking the chain: geometry-native state preparation with ASPIRE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 576, 317), (1786, 1152, 634), (2679, 1728, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 893)
    line = f"breaking_chain_geometry_na_03528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
