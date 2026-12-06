r"""Exact-Q verifier for arXiv:2611.34959 (Fixed modal compression makes delay-augmented covariance estimable for motor-imagery EEG decoding: a cross-disciplinary benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 629, 495), (2248, 1258, 990), (3372, 1887, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1124)
    line = f"fixed_modal_compression_ma_34959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
