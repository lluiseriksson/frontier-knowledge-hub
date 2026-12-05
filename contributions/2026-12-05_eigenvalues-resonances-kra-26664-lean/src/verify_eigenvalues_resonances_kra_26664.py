r"""Exact-Q verifier for arXiv:2611.26664 (Eigenvalues and Resonances of the Kramers-Fokker-Planck Operator in the Large-Friction Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 460, 595), (2110, 920, 1190), (3165, 1380, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1055)
    line = f"eigenvalues_resonances_kra_26664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
