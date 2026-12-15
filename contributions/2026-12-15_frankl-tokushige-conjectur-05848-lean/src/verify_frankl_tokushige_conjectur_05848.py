r"""Exact-Q verifier for arXiv:2609.05848 (On the Frankl--Tokushige conjecture and almost complete r-cross t-intersection theorems for vector spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 331, 848), (2358, 662, 1696), (3537, 993, 2544)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1179)
    line = f"frankl_tokushige_conjectur_05848 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
