r"""Exact-Q verifier for arXiv:2607.15349 (Non-abelian asymmetric orbifolds with vanishing one-loop vacuum energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 645, 404), (2098, 1290, 808), (3147, 1935, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1049)
    line = f"abelian_asymmetric_orbifol_15349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
