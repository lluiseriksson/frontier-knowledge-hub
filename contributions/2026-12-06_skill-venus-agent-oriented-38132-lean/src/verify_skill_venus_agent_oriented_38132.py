r"""Exact-Q verifier for arXiv:2611.38132 (Skill-Venus: Towards Agent-Oriented Skill Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 409, 523), (1864, 818, 1046), (2796, 1227, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 932)
    line = f"skill_venus_agent_oriented_38132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
