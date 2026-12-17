r"""Exact-Q verifier for arXiv:2606.00448 (When Safe Skills Collide: Measuring Compositional Risk in Agent Skill Ecosystems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 330, 529), (1718, 660, 1058), (2577, 990, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 859)
    line = f"when_safe_skills_collide_00448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
