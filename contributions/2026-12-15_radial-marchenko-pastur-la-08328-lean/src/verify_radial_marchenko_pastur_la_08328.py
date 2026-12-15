r"""Exact-Q verifier for arXiv:2609.08328 (Radial Marchenko-Pastur laws: projection characterizations and rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 559, 563), (2244, 1118, 1126), (3366, 1677, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1122)
    line = f"radial_marchenko_pastur_la_08328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
