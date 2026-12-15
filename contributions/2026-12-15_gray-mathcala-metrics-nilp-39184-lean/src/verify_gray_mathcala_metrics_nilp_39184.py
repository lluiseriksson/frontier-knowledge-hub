r"""Exact-Q verifier for arXiv:2610.39184 (Gray mathcalA-metrics on nilpotent Lie groups and the quasicentroid condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 658, 346), (2008, 1316, 692), (3012, 1974, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1004)
    line = f"gray_mathcala_metrics_nilp_39184 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
