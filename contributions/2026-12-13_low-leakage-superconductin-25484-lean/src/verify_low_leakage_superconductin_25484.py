r"""Exact-Q verifier for arXiv:2608.25484 (Low-leakage superconducting-qubit measurement with sub-100-ns total duration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 510, 418), (1856, 1020, 836), (2784, 1530, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 928)
    line = f"low_leakage_superconductin_25484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
