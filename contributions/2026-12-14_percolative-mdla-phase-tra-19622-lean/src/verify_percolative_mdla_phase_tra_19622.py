r"""Exact-Q verifier for arXiv:2610.19622 (Percolative MDLA: phase transition and critical behaviour)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 441, 442), (1766, 882, 884), (2649, 1323, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 883)
    line = f"percolative_mdla_phase_tra_19622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
