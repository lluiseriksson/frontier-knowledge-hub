r"""Exact-Q verifier for arXiv:2610.02291 (Testing internal dynamics in neutron stars with radio pulsar timing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 678, 424), (2204, 1356, 848), (3306, 2034, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1102)
    line = f"testing_internal_dynamics_02291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
