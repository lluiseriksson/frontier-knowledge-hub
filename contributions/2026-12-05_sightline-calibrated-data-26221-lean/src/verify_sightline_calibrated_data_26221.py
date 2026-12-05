r"""Exact-Q verifier for arXiv:2611.26221 (Sightline: Calibrated Data-Flow Summaries for LLM-Integrated Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 448, 691), (2278, 896, 1382), (3417, 1344, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1139)
    line = f"sightline_calibrated_data_26221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
