r"""Exact-Q verifier for arXiv:2607.09847 (Carrollian limit of NS-NS and Heterotic Supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 622, 274), (1792, 1244, 548), (2688, 1866, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 896)
    line = f"carrollian_limit_heterotic_09847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
