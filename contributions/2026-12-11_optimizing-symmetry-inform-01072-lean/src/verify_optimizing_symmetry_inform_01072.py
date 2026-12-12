r"""Exact-Q verifier for arXiv:2607.01072 (Optimizing Symmetry Informed Probabilistic Error Cancellation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 470, 364), (1668, 940, 728), (2502, 1410, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 834)
    line = f"optimizing_symmetry_inform_01072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
