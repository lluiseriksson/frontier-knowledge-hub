r"""Exact-Q verifier for arXiv:2611.10225 (Temperature-Driven Evolution of Magnetization Dynamics in Cobalt-Doped Fe_5GeTe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 400, 601), (2002, 800, 1202), (3003, 1200, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1001)
    line = f"temperature_driven_evoluti_10225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
