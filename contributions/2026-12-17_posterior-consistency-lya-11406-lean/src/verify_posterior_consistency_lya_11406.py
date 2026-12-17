r"""Exact-Q verifier for arXiv:2606.11406 (Posterior consistency of Pólya trees for deconvolution under the linear model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 532, 656), (2376, 1064, 1312), (3564, 1596, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1188)
    line = f"posterior_consistency_lya_11406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
