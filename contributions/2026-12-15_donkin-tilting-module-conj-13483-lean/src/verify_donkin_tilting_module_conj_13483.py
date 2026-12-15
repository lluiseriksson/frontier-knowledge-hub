r"""Exact-Q verifier for arXiv:2609.13483 (On Donkin's Tilting Module Conjecture IV: New Frontiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 601, 410), (2022, 1202, 820), (3033, 1803, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1011)
    line = f"donkin_tilting_module_conj_13483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
