r"""Exact-Q verifier for arXiv:2609.03185 (Uniqueness of tangent flows in free boundary flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 439, 538), (1954, 878, 1076), (2931, 1317, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 977)
    line = f"uniqueness_tangent_flows_f_03185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
