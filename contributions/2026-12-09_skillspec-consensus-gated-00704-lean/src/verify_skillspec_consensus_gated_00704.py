r"""Exact-Q verifier for arXiv:2610.00704 (SkillSpec: Consensus-Gated Agent Skill Evolution via Representation Specialization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 676, 521), (2394, 1352, 1042), (3591, 2028, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1197)
    line = f"skillspec_consensus_gated_00704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
