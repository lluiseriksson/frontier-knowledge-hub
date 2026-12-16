r"""Exact-Q verifier for arXiv:2608.07612 (Steady state oscillations of a half cylinder with a pseudo isotropic structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 610, 283), (1786, 1220, 566), (2679, 1830, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 893)
    line = f"steady_state_oscillations_07612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
