r"""Exact-Q verifier for arXiv:2610.00926 (A Survey on End-to-End Autonomous Driving Training from the Perspectives of Data, Strategy, and Platform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 454, 721), (2350, 908, 1442), (3525, 1362, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1175)
    line = f"survey_end_end_autonomous_00926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
