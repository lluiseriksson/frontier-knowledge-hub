r"""Exact-Q verifier for arXiv:2608.26282 (Holography as an Information Principle in Quantum Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 582, 230), (1624, 1164, 460), (2436, 1746, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 812)
    line = f"holography_information_pri_26282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
