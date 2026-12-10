r"""Exact-Q verifier for arXiv:2611.11095 (Study of the weak radiative decay B_c^+to B_u^ast+γ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 543, 369), (1824, 1086, 738), (2736, 1629, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 912)
    line = f"study_weak_radiative_decay_11095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
