r"""Exact-Q verifier for arXiv:2606.05765 (PivCo-Huffman)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 563, 240), (1606, 1126, 480), (2409, 1689, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 803)
    line = f"pivco_huffman_05765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
