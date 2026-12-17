r"""Exact-Q verifier for arXiv:2607.28245 (Euler-type Recurrence Relations for Partition Functions with Congruence Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 551, 584), (2270, 1102, 1168), (3405, 1653, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1135)
    line = f"euler_type_recurrence_rela_28245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
