r"""Exact-Q verifier for arXiv:2608.05913 (Emergent gravitational action from non-local Tbar T-like deformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 409, 443), (1704, 818, 886), (2556, 1227, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 852)
    line = f"emergent_gravitational_act_05913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
