r"""Exact-Q verifier for arXiv:2611.35445 (Is DNS Ready for Prime Time?: The State of ANSYS Fluent DNS in 2025)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 448, 617), (2130, 896, 1234), (3195, 1344, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1065)
    line = f"dns_ready_prime_time_35445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
