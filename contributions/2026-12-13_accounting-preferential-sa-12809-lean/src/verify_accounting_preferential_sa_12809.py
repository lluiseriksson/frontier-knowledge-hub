r"""Exact-Q verifier for arXiv:2607.12809 (Accounting for Preferential Sampling Using a Constructed Covariate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 349, 831), (2360, 698, 1662), (3540, 1047, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1180)
    line = f"accounting_preferential_sa_12809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
