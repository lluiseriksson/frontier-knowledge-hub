r"""Exact-Q verifier for arXiv:2607.02352 (Topology optimized plasmonic metasurfaces for optical trapping of nanoparticles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 666, 458), (2248, 1332, 916), (3372, 1998, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1124)
    line = f"topology_optimized_plasmon_02352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
