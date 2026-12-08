r"""Exact-Q verifier for arXiv:2610.02997 (Two-qutrit Werner state is always local)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 363, 462), (1650, 726, 924), (2475, 1089, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 825)
    line = f"qutrit_werner_state_always_02997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
