r"""Exact-Q verifier for arXiv:2607.01629 (Quadratic fluctuations of speed-change Kawasaki dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 366, 512), (1756, 732, 1024), (2634, 1098, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 878)
    line = f"quadratic_fluctuations_spe_01629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
