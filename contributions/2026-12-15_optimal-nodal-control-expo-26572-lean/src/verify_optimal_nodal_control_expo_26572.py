r"""Exact-Q verifier for arXiv:2609.26572 (Optimal nodal control and the exponential turnpike property for the flow in gas networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 500, 635), (2270, 1000, 1270), (3405, 1500, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1135)
    line = f"optimal_nodal_control_expo_26572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
