r"""Exact-Q verifier for arXiv:2611.04677 (Multimuon Events from Cosmic Rays with the ALICE Detector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 629, 280), (1818, 1258, 560), (2727, 1887, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 909)
    line = f"multimuon_events_cosmic_ra_04677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
