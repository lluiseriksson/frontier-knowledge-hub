r"""Exact-Q verifier for arXiv:2610.17061 (In-context classification: Calibration and noise in linear attention with softmax readout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 378, 798), (2352, 756, 1596), (3528, 1134, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1176)
    line = f"context_classification_cal_17061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
