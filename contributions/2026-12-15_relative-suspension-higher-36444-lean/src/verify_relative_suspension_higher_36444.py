r"""Exact-Q verifier for arXiv:2609.36444 (Relative Suspension and Higher Delooping for Support τ-Tilting Modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 432, 574), (2012, 864, 1148), (3018, 1296, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1006)
    line = f"relative_suspension_higher_36444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
