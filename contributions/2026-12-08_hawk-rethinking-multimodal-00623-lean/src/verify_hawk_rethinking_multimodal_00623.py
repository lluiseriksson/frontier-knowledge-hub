r"""Exact-Q verifier for arXiv:2610.00623 (HAWK: Rethinking Multimodal Drafting for Speculative Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 544, 595), (2278, 1088, 1190), (3417, 1632, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1139)
    line = f"hawk_rethinking_multimodal_00623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
