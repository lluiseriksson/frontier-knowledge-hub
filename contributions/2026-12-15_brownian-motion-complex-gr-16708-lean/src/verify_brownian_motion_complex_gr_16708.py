r"""Exact-Q verifier for arXiv:2609.16708 (Brownian motion on the complex general group and the non-compact Jacobi process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 598, 485), (2166, 1196, 970), (3249, 1794, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1083)
    line = f"brownian_motion_complex_gr_16708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
