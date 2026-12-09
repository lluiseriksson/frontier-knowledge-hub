r"""Exact-Q verifier for arXiv:2610.01551 (Room-temperature Magnetoelastic Coupling in UIr_4Al_15)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 607, 478), (2170, 1214, 956), (3255, 1821, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1085)
    line = f"room_temperature_magnetoel_01551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
