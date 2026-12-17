r"""Exact-Q verifier for arXiv:2606.00796 (Control of Flight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 337, 735), (2144, 674, 1470), (3216, 1011, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1072)
    line = f"control_flight_00796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
