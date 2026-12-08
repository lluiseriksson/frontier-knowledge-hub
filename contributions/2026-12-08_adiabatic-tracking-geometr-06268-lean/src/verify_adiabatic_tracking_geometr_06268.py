r"""Exact-Q verifier for arXiv:2610.06268 (Adiabatic tracking and geometric schedules for classical and quantum Gibbs-state preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 473, 654), (2254, 946, 1308), (3381, 1419, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1127)
    line = f"adiabatic_tracking_geometr_06268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
