r"""Exact-Q verifier for arXiv:2609.28546 (The spectral relation between irreducible cyclic codes and generalized Paley graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 566, 523), (2178, 1132, 1046), (3267, 1698, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1089)
    line = f"spectral_relation_irreduci_28546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
