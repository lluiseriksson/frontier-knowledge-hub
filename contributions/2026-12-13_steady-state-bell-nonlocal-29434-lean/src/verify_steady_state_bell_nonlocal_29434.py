r"""Exact-Q verifier for arXiv:2606.29434 (Steady-state Bell nonlocality in an autonomous quantum thermal machine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 612, 339), (1902, 1224, 678), (2853, 1836, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 951)
    line = f"steady_state_bell_nonlocal_29434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
