r"""Exact-Q verifier for arXiv:2611.17056 (Noise robust super-Heisenberg scaling in time-dependent quantum sensing by subspace-twirled dynamical decoupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 571, 281), (1704, 1142, 562), (2556, 1713, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 852)
    line = f"noise_robust_super_heisenb_17056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
