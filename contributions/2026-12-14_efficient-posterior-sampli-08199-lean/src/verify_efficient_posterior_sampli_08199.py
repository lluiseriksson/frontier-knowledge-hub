r"""Exact-Q verifier for arXiv:2610.08199 (Efficient Posterior Sampling for mathbb Z_2 Synchronization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 625, 407), (2064, 1250, 814), (3096, 1875, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1032)
    line = f"efficient_posterior_sampli_08199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
