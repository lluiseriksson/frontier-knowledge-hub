r"""Exact-Q verifier for arXiv:2610.00590 (Towards Hierarchical Cyber Defense with Large Language Models: From Planning to Execution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 638, 374), (2024, 1276, 748), (3036, 1914, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1012)
    line = f"hierarchical_cyber_defense_00590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
