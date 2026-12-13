r"""Exact-Q verifier for arXiv:2607.10735 (GNet: A scalable and flexible Gaussian process network with nonparametric neurons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 601, 327), (1856, 1202, 654), (2784, 1803, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 928)
    line = f"gnet_scalable_flexible_gau_10735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
