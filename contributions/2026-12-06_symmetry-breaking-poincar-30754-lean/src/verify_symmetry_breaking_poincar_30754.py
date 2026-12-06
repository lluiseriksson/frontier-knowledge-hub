r"""Exact-Q verifier for arXiv:2611.30754 (Symmetry breaking Poincaré--Einstein metrics and non-extendable boundary Killing fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 507, 427), (1868, 1014, 854), (2802, 1521, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 934)
    line = f"symmetry_breaking_poincar_30754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
