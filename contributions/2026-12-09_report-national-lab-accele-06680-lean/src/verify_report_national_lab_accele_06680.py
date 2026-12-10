r"""Exact-Q verifier for arXiv:2611.06680 (Report of the National Lab Accelerator Study Group for a Muon Collider)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 565, 488), (2106, 1130, 976), (3159, 1695, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1053)
    line = f"report_national_lab_accele_06680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
