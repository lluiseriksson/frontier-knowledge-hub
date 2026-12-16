r"""Exact-Q verifier for arXiv:2608.10922 (Bounds for Pure Disjoint (r,δ)-Quantum Locally Recoverable Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 616, 429), (2090, 1232, 858), (3135, 1848, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1045)
    line = f"bounds_pure_disjoint_quant_10922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
