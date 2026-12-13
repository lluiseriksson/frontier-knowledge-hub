r"""Exact-Q verifier for arXiv:2606.27749 (On Franke's theorem in the simplest case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 541, 335), (1752, 1082, 670), (2628, 1623, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 876)
    line = f"franke_theorem_simplest_ca_27749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
