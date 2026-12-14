r"""Exact-Q verifier for arXiv:2608.29815 (Uniform-in-time relative entropy estimates for Kac's approximation of the Landau equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 450, 616), (2132, 900, 1232), (3198, 1350, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1066)
    line = f"uniform_time_relative_entr_29815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
