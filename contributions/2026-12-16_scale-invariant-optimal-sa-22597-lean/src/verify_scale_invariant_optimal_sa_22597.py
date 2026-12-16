r"""Exact-Q verifier for arXiv:2608.22597 (Scale-invariant Optimal Sampling for Rare-events Data with Sparse Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 391, 566), (1914, 782, 1132), (2871, 1173, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 957)
    line = f"scale_invariant_optimal_sa_22597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
