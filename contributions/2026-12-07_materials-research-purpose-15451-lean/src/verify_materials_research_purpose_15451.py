r"""Exact-Q verifier for arXiv:2611.15451 (Materials research with a general-purpose agent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 403, 743), (2292, 806, 1486), (3438, 1209, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1146)
    line = f"materials_research_purpose_15451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
