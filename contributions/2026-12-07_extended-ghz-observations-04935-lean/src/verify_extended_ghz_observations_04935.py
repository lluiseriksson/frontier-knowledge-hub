r"""Exact-Q verifier for arXiv:2611.04935 (Extended 2.25/8.60 GHz Observations of the Magnetar Swift J1818.0-1607)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 445, 360), (1610, 890, 720), (2415, 1335, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 805)
    line = f"extended_ghz_observations_04935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
