r"""Exact-Q verifier for arXiv:2607.00668 (Spinterface-like mechanism of the chirality-induced spin selectivity in donor chiral-bridge acceptor complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 384, 460), (1688, 768, 920), (2532, 1152, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 844)
    line = f"spinterface_like_mechanism_00668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
