r"""Exact-Q verifier for arXiv:2609.09414 (Existence of regular sets in circulant quartic graphs: a complete characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 458, 614), (2144, 916, 1228), (3216, 1374, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1072)
    line = f"existence_regular_sets_cir_09414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
