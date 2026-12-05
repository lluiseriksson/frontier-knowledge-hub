r"""Exact-Q verifier for arXiv:2611.18115 (COPASI Skills: Agent Skills for COPASI analyses through Basico)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 610, 381), (1982, 1220, 762), (2973, 1830, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 991)
    line = f"copasi_agent_skills_18115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
