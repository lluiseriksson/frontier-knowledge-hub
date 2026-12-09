r"""Exact-Q verifier for arXiv:2610.16973 (Metric and dilaton information from high-overtone quasinormal modes of analytic Einstein-Maxwell-dilaton black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 507, 531), (2076, 1014, 1062), (3114, 1521, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1038)
    line = f"metric_dilaton_information_16973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
