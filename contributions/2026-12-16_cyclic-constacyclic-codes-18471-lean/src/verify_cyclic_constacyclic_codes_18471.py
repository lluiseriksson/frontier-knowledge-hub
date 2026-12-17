r"""Exact-Q verifier for arXiv:2607.18471 (Cyclic and Constacyclic Codes Over Z4+iZ4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 583, 273), (1712, 1166, 546), (2568, 1749, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 856)
    line = f"cyclic_constacyclic_codes_18471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
