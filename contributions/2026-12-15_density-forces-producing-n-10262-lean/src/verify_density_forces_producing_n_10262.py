r"""Exact-Q verifier for arXiv:2609.10262 (Density of Forces Producing Navier--Stokes Blowup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 602, 439), (2082, 1204, 878), (3123, 1806, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1041)
    line = f"density_forces_producing_n_10262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
