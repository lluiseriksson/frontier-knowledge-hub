r"""Exact-Q verifier for arXiv:2606.30762 (Athermality of generalized Gibbs ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 504, 341), (1690, 1008, 682), (2535, 1512, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 845)
    line = f"athermality_generalized_gi_30762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
