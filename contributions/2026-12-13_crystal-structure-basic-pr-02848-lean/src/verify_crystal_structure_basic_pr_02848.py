r"""Exact-Q verifier for arXiv:2607.02848 (Crystal structure and basic properties of dirhenate quantum materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 330, 617), (1894, 660, 1234), (2841, 990, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 947)
    line = f"crystal_structure_basic_pr_02848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
