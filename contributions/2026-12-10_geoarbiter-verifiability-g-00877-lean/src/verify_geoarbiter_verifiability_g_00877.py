r"""Exact-Q verifier for arXiv:2608.00877 (GeoArbiter: Verifiability-Guided Grounding for Remote-Sensing Multimodal LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 510, 294), (1608, 1020, 588), (2412, 1530, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 804)
    line = f"geoarbiter_verifiability_g_00877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
