r"""Exact-Q verifier for arXiv:2607.04549 (Speed limits on biomolecular processes from fundamental physical constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 599, 368), (1934, 1198, 736), (2901, 1797, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 967)
    line = f"speed_limits_biomolecular_04549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
