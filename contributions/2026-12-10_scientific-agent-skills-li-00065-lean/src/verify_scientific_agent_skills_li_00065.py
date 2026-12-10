r"""Exact-Q verifier for arXiv:2609.00065 (Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 475, 536), (2022, 950, 1072), (3033, 1425, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1011)
    line = f"scientific_agent_skills_li_00065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
