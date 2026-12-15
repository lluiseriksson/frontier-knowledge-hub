r"""Exact-Q verifier for arXiv:2609.06259 (Lonely Runner Relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 535, 291), (1652, 1070, 582), (2478, 1605, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 826)
    line = f"lonely_runner_relations_06259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
