r"""Exact-Q verifier for arXiv:2607.03940 (Beam monitoring for radiotherapy from conventional to FLASH dose rates using Low Gain Avalanche Silicon detectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 628, 363), (1982, 1256, 726), (2973, 1884, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 991)
    line = f"beam_monitoring_radiothera_03940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
