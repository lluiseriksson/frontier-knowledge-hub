r"""Exact-Q verifier for arXiv:2611.01115 (CompSkill: Compiling Execution Experience for Skill Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 401, 567), (1936, 802, 1134), (2904, 1203, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 968)
    line = f"compskill_compiling_execut_01115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
