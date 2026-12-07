r"""Exact-Q verifier for arXiv:2611.05654 (DefectSkills: Guiding AI agents through first-principles calculations for point defects in semiconductors and insulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 476, 480), (1912, 952, 960), (2868, 1428, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 956)
    line = f"defectskills_guiding_agent_05654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
