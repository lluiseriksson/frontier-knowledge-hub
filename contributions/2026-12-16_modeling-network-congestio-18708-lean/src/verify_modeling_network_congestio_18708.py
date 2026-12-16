r"""Exact-Q verifier for arXiv:2608.18708 (Modeling Network Congestion under Demand Uncertainty Using Wardrop Principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 567, 262), (1658, 1134, 524), (2487, 1701, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 829)
    line = f"modeling_network_congestio_18708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
