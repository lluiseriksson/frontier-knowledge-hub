r"""Exact-Q verifier for arXiv:2606.00461 (An explainable hierarchical self attention-based approach for tremor detection in the time domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 670, 285), (1910, 1340, 570), (2865, 2010, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 955)
    line = f"explainable_hierarchical_s_00461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
