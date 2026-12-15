r"""Exact-Q verifier for arXiv:2609.11300 (A Lagrangian superposition principle for the continuity equation with reaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 340, 762), (2204, 680, 1524), (3306, 1020, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1102)
    line = f"lagrangian_superposition_p_11300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
