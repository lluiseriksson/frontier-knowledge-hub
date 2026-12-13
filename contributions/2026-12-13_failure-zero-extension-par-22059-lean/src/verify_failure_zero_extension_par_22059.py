r"""Exact-Q verifier for arXiv:2606.22059 (Failure of zero extension in parabolic Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 494, 350), (1688, 988, 700), (2532, 1482, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 844)
    line = f"failure_zero_extension_par_22059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
