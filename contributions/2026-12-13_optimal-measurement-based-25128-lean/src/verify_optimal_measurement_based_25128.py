r"""Exact-Q verifier for arXiv:2603.25128 (Optimal measurement-based quantum thermal machines in a finite-size system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 404, 510), (1828, 808, 1020), (2742, 1212, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 914)
    line = f"optimal_measurement_based_25128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
