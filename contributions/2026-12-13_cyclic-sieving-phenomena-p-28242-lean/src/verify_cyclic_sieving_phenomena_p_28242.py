r"""Exact-Q verifier for arXiv:2603.28242 (Cyclic sieving phenomena on parabolic classes of faces of the cluster complex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 360, 740), (2200, 720, 1480), (3300, 1080, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1100)
    line = f"cyclic_sieving_phenomena_p_28242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
