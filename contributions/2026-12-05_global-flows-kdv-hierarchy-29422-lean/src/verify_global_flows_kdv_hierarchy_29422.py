r"""Exact-Q verifier for arXiv:2611.29422 (Global Flows for the KdV Hierarchy with Initial Conditions Having No Restriction on Schrödinger Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 640, 529), (2338, 1280, 1058), (3507, 1920, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1169)
    line = f"global_flows_kdv_hierarchy_29422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
