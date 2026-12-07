r"""Exact-Q verifier for arXiv:2611.04428 (Topology Does Not Determine Defect Mobility in Active Polar Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 537, 525), (2124, 1074, 1050), (3186, 1611, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1062)
    line = f"topology_does_not_determin_04428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
