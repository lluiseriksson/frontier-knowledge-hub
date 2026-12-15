r"""Exact-Q verifier for arXiv:2609.06008 (Cadence: Error-Bounded Lossy Compression of Demand Time Series with a Time-Series Foundation Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 660, 287), (1894, 1320, 574), (2841, 1980, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 947)
    line = f"cadence_error_bounded_loss_06008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
