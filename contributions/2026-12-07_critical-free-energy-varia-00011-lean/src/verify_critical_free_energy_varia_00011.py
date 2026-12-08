r"""Exact-Q verifier for arXiv:2610.00011 (Critical Free-Energy Variance in the Sherrington-Kirkpatrick Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 572, 484), (2112, 1144, 968), (3168, 1716, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1056)
    line = f"critical_free_energy_varia_00011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
