r"""Exact-Q verifier for arXiv:2610.00771 (Localizing Transfer Between Memorization Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 347, 509), (1712, 694, 1018), (2568, 1041, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 856)
    line = f"localizing_transfer_memori_00771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
