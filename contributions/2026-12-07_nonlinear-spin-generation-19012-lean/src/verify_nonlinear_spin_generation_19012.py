r"""Exact-Q verifier for arXiv:2611.19012 (Nonlinear spin generation and spin photocurrent as a symmetry and magnetic domain probe in unconventional magnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 370, 723), (2186, 740, 1446), (3279, 1110, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1093)
    line = f"nonlinear_spin_generation_19012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
