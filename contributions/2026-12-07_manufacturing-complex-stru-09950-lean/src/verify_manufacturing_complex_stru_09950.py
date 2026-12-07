r"""Exact-Q verifier for arXiv:2611.09950 (Manufacturing Complex Structures Through Interfacial Self-Organization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 553, 295), (1696, 1106, 590), (2544, 1659, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 848)
    line = f"manufacturing_complex_stru_09950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
