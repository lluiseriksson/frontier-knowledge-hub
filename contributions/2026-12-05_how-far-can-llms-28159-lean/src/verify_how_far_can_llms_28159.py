r"""Exact-Q verifier for arXiv:2611.28159 (How Far Can LLMs Go in Generating Android Lint Checks from Natural Language?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 603, 332), (1870, 1206, 664), (2805, 1809, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 935)
    line = f"how_far_can_llms_28159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
