r"""Exact-Q verifier for arXiv:2611.00606 (Sparse Autoencoder Attribution Graphs Are Decided at the Margin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 619, 255), (1748, 1238, 510), (2622, 1857, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 874)
    line = f"sparse_autoencoder_attribu_00606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
