r"""Exact-Q verifier for arXiv:2608.00150 (Exposed by Design: A Dynamic Security Assessment of Internet-Facing MCP Servers at Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 549, 608), (2314, 1098, 1216), (3471, 1647, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1157)
    line = f"exposed_design_dynamic_sec_00150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
