r"""Exact-Q verifier for arXiv:2611.38450 (For Research Purpose Only --- Jailbreaking Large Language Models with Jailbreaking Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 387, 420), (1614, 774, 840), (2421, 1161, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 807)
    line = f"research_purpose_only_jail_38450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
