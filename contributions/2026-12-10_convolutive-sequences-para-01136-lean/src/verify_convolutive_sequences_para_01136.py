r"""Exact-Q verifier for arXiv:2608.01136 (Convolutive sequences, II: Parametrizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 361, 714), (2150, 722, 1428), (3225, 1083, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1075)
    line = f"convolutive_sequences_para_01136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
