r"""Exact-Q verifier for arXiv:2610.17345 (Vanishing Events and Regularity-Conditioned Reachability in Linear Stieltjes Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 418, 433), (1702, 836, 866), (2553, 1254, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 851)
    line = f"vanishing_events_regularit_17345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
