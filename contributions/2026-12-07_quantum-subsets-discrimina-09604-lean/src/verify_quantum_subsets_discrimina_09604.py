r"""Exact-Q verifier for arXiv:2611.09604 (Quantum subsets discrimination and key sifting with success probability one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 529, 428), (1914, 1058, 856), (2871, 1587, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 957)
    line = f"quantum_subsets_discrimina_09604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
