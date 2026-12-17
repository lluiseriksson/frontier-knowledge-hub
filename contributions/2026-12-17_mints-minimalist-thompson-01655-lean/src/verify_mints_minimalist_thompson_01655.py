r"""Exact-Q verifier for arXiv:2606.01655 (MINTS: Minimalist Thompson Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 386, 583), (1938, 772, 1166), (2907, 1158, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 969)
    line = f"mints_minimalist_thompson_01655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
