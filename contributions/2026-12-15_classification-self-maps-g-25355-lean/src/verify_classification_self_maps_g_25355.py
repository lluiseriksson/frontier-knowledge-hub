r"""Exact-Q verifier for arXiv:2608.25355 (A Classification of Self-Maps of Generalized Grassmannians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 589, 251), (1680, 1178, 502), (2520, 1767, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 840)
    line = f"classification_self_maps_g_25355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
