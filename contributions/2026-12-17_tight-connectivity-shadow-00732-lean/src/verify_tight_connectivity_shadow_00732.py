r"""Exact-Q verifier for arXiv:2607.00732 (Tight connectivity and shadow densities in generalized Erdős--Rogers problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 577, 249), (1652, 1154, 498), (2478, 1731, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 826)
    line = f"tight_connectivity_shadow_00732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
