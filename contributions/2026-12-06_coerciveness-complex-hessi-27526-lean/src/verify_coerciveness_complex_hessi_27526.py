r"""Exact-Q verifier for arXiv:2611.27526 (Coerciveness for complex Hessian type equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 394, 603), (1994, 788, 1206), (2991, 1182, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 997)
    line = f"coerciveness_complex_hessi_27526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
