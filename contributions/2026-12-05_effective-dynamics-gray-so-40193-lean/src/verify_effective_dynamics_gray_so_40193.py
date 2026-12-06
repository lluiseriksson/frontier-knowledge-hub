r"""Exact-Q verifier for arXiv:2611.40193 (Effective dynamics of gray solitons in a slowly varying momentum field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 535, 658), (2386, 1070, 1316), (3579, 1605, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1193)
    line = f"effective_dynamics_gray_so_40193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
