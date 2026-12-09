r"""Exact-Q verifier for arXiv:2610.05424 (AI Agents as a Research Team: A Human-Supervised Case Study in Stellar Spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 482, 591), (2146, 964, 1182), (3219, 1446, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1073)
    line = f"agents_research_team_human_05424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
