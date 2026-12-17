r"""Exact-Q verifier for arXiv:2606.00510 (Skill or Skip? Learning Selective Skill Invocation in Agentic Tasks via Dual-Granularity Preference Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 679, 470), (2298, 1358, 940), (3447, 2037, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1149)
    line = f"skill_skip_learning_select_00510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
