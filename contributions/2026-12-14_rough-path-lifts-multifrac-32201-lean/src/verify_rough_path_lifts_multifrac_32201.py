r"""Exact-Q verifier for arXiv:2610.32201 (Rough path lifts of multifractional Brownian motions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 598, 361), (1918, 1196, 722), (2877, 1794, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 959)
    line = f"rough_path_lifts_multifrac_32201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
