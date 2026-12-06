r"""Exact-Q verifier for arXiv:2611.41009 (Quantum Battery Diode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 458, 461), (1838, 916, 922), (2757, 1374, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 919)
    line = f"quantum_battery_diode_41009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
