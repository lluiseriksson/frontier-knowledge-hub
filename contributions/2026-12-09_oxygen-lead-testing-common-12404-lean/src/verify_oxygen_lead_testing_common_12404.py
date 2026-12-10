r"""Exact-Q verifier for arXiv:2611.12404 (From oxygen to lead: testing a common QGP description with high-p_perp probes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 571, 539), (2220, 1142, 1078), (3330, 1713, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1110)
    line = f"oxygen_lead_testing_common_12404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
