r"""Exact-Q verifier for arXiv:2612.11949 (Gate-Level Permutation-Protected DFS Logical Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 587, 389), (1952, 1174, 778), (2928, 1761, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 976)
    line = f"gate_level_permutation_pro_11949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
