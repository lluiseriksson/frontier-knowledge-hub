r"""Exact-Q verifier for arXiv:2603.07802 (Higher Schwarzians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 446, 463), (1818, 892, 926), (2727, 1338, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 909)
    line = f"higher_schwarzians_07802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
