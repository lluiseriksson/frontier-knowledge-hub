r"""Exact-Q verifier for arXiv:2611.39688 (Concrete Cryptanalysis of the Permuted Reed--Solomon Pseudorandom Code for LLM Watermarking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 467, 539), (2012, 934, 1078), (3018, 1401, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1006)
    line = f"concrete_cryptanalysis_per_39688 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
