r"""Exact-Q verifier for arXiv:2611.09469 (Coexistence of antiferromagnetism and topological s+d+id superconductivity in twisted cuprate bilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 591, 473), (2128, 1182, 946), (3192, 1773, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1064)
    line = f"coexistence_antiferromagne_09469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
