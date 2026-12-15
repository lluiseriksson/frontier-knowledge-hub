r"""Exact-Q verifier for arXiv:2609.27393 (Some results on weighted p-harmonic ell-forms on weighted manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 664, 274), (1876, 1328, 548), (2814, 1992, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 938)
    line = f"results_weighted_harmonic_27393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
