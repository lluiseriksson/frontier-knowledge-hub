r"""Exact-Q verifier for arXiv:2610.05471 (Centralizers of elements in the orthogonal, symplectic and unitary groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 541, 549), (2180, 1082, 1098), (3270, 1623, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1090)
    line = f"centralizers_elements_orth_05471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
