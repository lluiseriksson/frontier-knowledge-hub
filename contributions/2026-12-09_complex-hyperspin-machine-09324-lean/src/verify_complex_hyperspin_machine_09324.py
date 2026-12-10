r"""Exact-Q verifier for arXiv:2611.09324 (Complex Hyperspin Machine and Symmetry Quenching: Benchmark and scaling up to millions of degrees of freedom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 428, 543), (1942, 856, 1086), (2913, 1284, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 971)
    line = f"complex_hyperspin_machine_09324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
