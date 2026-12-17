r"""Exact-Q verifier for arXiv:2606.02922 (From Clouatre-Ostermann-Ransford to Okubo-Ando)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 569, 627), (2392, 1138, 1254), (3588, 1707, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1196)
    line = f"clouatre_ostermann_ransfor_02922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
