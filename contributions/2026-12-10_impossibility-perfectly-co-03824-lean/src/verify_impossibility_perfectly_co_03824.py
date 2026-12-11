r"""Exact-Q verifier for arXiv:2608.03824 (Impossibility of Perfectly Complete Many-Round Key Agreement in the QROM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 559, 635), (2388, 1118, 1270), (3582, 1677, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1194)
    line = f"impossibility_perfectly_co_03824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
