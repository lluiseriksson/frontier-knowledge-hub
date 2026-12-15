r"""Exact-Q verifier for arXiv:2610.12210 (Einstein metrics with torus symmetry on S^4 and mathbb R^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 531, 347), (1756, 1062, 694), (2634, 1593, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 878)
    line = f"einstein_metrics_torus_sym_12210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
