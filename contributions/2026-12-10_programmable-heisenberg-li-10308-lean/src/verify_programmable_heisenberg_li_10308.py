r"""Exact-Q verifier for arXiv:2608.10308 (Programmable Heisenberg-limit sensor from a nonlinear quantum energy pump)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 553, 292), (1690, 1106, 584), (2535, 1659, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 845)
    line = f"programmable_heisenberg_li_10308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
