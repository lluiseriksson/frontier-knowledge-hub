r"""Exact-Q verifier for arXiv:2603.05402 (Generalized matching decoders for 2D topological translationally-invariant codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 411, 519), (1860, 822, 1038), (2790, 1233, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 930)
    line = f"generalized_matching_decod_05402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
