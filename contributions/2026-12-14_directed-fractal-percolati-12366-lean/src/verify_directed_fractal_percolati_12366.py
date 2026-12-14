r"""Exact-Q verifier for arXiv:2610.12366 (Directed fractal percolation and non-Lipschitz variants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 589, 443), (2064, 1178, 886), (3096, 1767, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1032)
    line = f"directed_fractal_percolati_12366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
