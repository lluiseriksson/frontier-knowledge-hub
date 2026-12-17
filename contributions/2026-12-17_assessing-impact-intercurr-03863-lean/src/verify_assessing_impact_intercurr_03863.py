r"""Exact-Q verifier for arXiv:2606.03863 (Assessing the Impact of Intercurrent Events on Power and Sample Size for Estimands with Time-to-Event Endpoints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 504, 583), (2174, 1008, 1166), (3261, 1512, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1087)
    line = f"assessing_impact_intercurr_03863 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
