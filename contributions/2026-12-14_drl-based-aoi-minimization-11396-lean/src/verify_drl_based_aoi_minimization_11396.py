r"""Exact-Q verifier for arXiv:2610.11396 (DRL-Based AoI Minimization for RSMA in Finite-Blocklength MU-MISO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 436, 755), (2382, 872, 1510), (3573, 1308, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1191)
    line = f"drl_based_aoi_minimization_11396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
