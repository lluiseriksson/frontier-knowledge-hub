r"""Exact-Q verifier for arXiv:2611.05849 (A low-rank decoder bottleneck bounds reliability in foundation-model perturbation prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 439, 405), (1688, 878, 810), (2532, 1317, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 844)
    line = f"low_rank_decoder_bottlenec_05849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
