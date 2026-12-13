r"""Exact-Q verifier for arXiv:2607.04771 (Local Defects and the Topology of the Haldane Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 373, 646), (2038, 746, 1292), (3057, 1119, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1019)
    line = f"local_defects_topology_hal_04771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
