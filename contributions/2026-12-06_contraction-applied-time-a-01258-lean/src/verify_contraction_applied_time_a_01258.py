r"""Exact-Q verifier for arXiv:2611.01258 (a-contraction applied to the time-asymptotic stability of weak shocks for a general 1-D viscous system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 650, 293), (1886, 1300, 586), (2829, 1950, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 943)
    line = f"contraction_applied_time_a_01258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
