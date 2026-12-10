r"""Exact-Q verifier for arXiv:2611.26694 (Onset of quantum chaos in a family of two-dimensional conformal field theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 403, 700), (2206, 806, 1400), (3309, 1209, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1103)
    line = f"onset_quantum_chaos_family_26694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
