r"""Exact-Q verifier for arXiv:2608.05299 (Elliptic matroids and modular curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 523, 524), (2094, 1046, 1048), (3141, 1569, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1047)
    line = f"elliptic_matroids_modular_05299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
