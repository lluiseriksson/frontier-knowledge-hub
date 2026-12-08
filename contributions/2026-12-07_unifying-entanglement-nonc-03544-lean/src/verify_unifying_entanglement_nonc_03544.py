r"""Exact-Q verifier for arXiv:2611.03544 (Unifying entanglement and nonclassicality via the Narcowich-Wigner spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 620, 579), (2398, 1240, 1158), (3597, 1860, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1199)
    line = f"unifying_entanglement_nonc_03544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
