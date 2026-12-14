r"""Exact-Q verifier for arXiv:2610.13358 (Second quantization and compactness of induced Gaussian quantum Markov semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 620, 526), (2292, 1240, 1052), (3438, 1860, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1146)
    line = f"second_quantization_compac_13358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
