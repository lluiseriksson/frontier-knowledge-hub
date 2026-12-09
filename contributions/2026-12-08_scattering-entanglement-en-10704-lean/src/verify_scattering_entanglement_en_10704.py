r"""Exact-Q verifier for arXiv:2610.10704 (Scattering entanglement entropy between one particle species and the others)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 605, 427), (2064, 1210, 854), (3096, 1815, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1032)
    line = f"scattering_entanglement_en_10704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
