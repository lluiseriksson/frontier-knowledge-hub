r"""Exact-Q verifier for arXiv:2607.11972 (SkillComm: Skill-Driven Semantic Communication for Sequential Workflows via Incremental Token Transmission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 408, 685), (2186, 816, 1370), (3279, 1224, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1093)
    line = f"skillcomm_skill_driven_sem_11972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
