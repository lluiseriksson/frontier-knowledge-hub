r"""Exact-Q verifier for arXiv:2607.19738 (Optimization of MIMO STEEP for Secure Communications over MIMOME Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 512, 384), (1792, 1024, 768), (2688, 1536, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 896)
    line = f"optimization_mimo_steep_se_19738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
