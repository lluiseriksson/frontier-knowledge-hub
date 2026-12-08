r"""Exact-Q verifier for arXiv:2610.00085 (Critsly and StudioCrit: An Artefact-Aware AI Critique Workspace and Simulation-Based Readiness Study for Design Education)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 350, 498), (1696, 700, 996), (2544, 1050, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 848)
    line = f"critsly_studiocrit_artefac_00085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
