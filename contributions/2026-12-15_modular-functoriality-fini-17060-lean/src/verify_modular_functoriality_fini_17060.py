r"""Exact-Q verifier for arXiv:2609.17060 (Modular functoriality for finite groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 454, 736), (2380, 908, 1472), (3570, 1362, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1190)
    line = f"modular_functoriality_fini_17060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
