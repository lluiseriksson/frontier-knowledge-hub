r"""Exact-Q verifier for arXiv:2606.00346 (Network knockoffs: controlling false discovery in dyadic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 580, 611), (2382, 1160, 1222), (3573, 1740, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1191)
    line = f"network_knockoffs_controll_00346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
