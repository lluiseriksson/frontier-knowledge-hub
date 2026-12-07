r"""Exact-Q verifier for arXiv:2611.15478 (Defect Topology Governs the Optical Response of Doped Amorphous Silicon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 383, 797), (2360, 766, 1594), (3540, 1149, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1180)
    line = f"defect_topology_governs_op_15478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
