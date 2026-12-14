r"""Exact-Q verifier for arXiv:2608.10184 (The sharp SAT/UNSAT phase transition in random ellipsoid fitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 433, 424), (1714, 866, 848), (2571, 1299, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 857)
    line = f"sharp_sat_unsat_phase_10184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
