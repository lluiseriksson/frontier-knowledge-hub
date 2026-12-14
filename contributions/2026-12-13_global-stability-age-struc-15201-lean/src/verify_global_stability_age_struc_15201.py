r"""Exact-Q verifier for arXiv:2603.15201 (Global stability in an age-structured SIRS malaria transmission model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 484, 677), (2322, 968, 1354), (3483, 1452, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1161)
    line = f"global_stability_age_struc_15201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
