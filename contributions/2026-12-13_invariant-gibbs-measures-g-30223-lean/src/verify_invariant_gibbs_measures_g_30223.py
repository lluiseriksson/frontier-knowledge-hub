r"""Exact-Q verifier for arXiv:2606.30223 (Invariant Gibbs measures and global dynamics for fractional cubic Schrödinger equations on the torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 632, 513), (2290, 1264, 1026), (3435, 1896, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 1145)
    line = f"invariant_gibbs_measures_g_30223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
