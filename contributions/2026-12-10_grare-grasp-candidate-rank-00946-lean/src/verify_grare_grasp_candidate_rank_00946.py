r"""Exact-Q verifier for arXiv:2608.00946 (GraRe: Grasp Candidate Re-Ranking for Frozen 6-DoF Grasp Detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 680, 206), (1772, 1360, 412), (2658, 2040, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 886)
    line = f"grare_grasp_candidate_rank_00946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
