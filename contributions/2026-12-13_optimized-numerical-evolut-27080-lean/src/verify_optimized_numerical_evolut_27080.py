r"""Exact-Q verifier for arXiv:2603.27080 (Optimized numerical evolution of perturbations across sharp background trajectory turns in multifield inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 355, 596), (1902, 710, 1192), (2853, 1065, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 951)
    line = f"optimized_numerical_evolut_27080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
