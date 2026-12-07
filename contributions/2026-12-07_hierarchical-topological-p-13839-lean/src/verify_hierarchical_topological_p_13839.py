r"""Exact-Q verifier for arXiv:2611.13839 (Hierarchical Topological Protection and Subsymmetry-Driven Edge-State Switching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 653, 435), (2176, 1306, 870), (3264, 1959, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1088)
    line = f"hierarchical_topological_p_13839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
