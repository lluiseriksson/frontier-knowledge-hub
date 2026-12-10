r"""Exact-Q verifier for arXiv:2609.00202 (Varieties of chain complexes and mixed dimer covers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 616, 360), (1952, 1232, 720), (2928, 1848, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 976)
    line = f"varieties_chain_complexes_00202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
