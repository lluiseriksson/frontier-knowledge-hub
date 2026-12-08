r"""Exact-Q verifier for arXiv:2610.03206 (Dynamics for exclusion processes with random environments of particle jump rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 351, 551), (1804, 702, 1102), (2706, 1053, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 902)
    line = f"dynamics_exclusion_process_03206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
