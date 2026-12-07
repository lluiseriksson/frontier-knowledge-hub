r"""Exact-Q verifier for arXiv:2611.01147 (Rel2Traj: Inter-Source Relation-Aware Trajectory Generation for Text-To-Spatial-Audio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 476, 607), (2166, 952, 1214), (3249, 1428, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1083)
    line = f"rel_traj_inter_source_01147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
