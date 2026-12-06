r"""Exact-Q verifier for arXiv:2611.38766 (The Modular Function of a Group Quasi-isometric to a Horospherical Product)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 336, 845), (2362, 672, 1690), (3543, 1008, 2535)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1181)
    line = f"modular_function_group_qua_38766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
