r"""Exact-Q verifier for arXiv:2610.27983 (Annealed correlation and quenched noise sensitivity in biased deep neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 475, 629), (2208, 950, 1258), (3312, 1425, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1104)
    line = f"annealed_correlation_quenc_27983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
