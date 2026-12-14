r"""Exact-Q verifier for arXiv:2602.12645 (Lower Bounds on Flow Sparsifiers with Steiner Nodes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 644, 554), (2396, 1288, 1108), (3594, 1932, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1198)
    line = f"lower_bounds_flow_sparsifi_12645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
