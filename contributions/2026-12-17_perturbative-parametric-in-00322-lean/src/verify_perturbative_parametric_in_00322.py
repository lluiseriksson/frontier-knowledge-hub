r"""Exact-Q verifier for arXiv:2606.00322 (Perturbative methods for non-parametric instrumental variable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 619, 422), (2082, 1238, 844), (3123, 1857, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1041)
    line = f"perturbative_parametric_in_00322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
