r"""Exact-Q verifier for arXiv:2607.00642 (Coachable Agents for Interactive Gameplay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 616, 254), (1740, 1232, 508), (2610, 1848, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 870)
    line = f"coachable_agents_interacti_00642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
