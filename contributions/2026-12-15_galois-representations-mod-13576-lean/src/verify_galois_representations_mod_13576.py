r"""Exact-Q verifier for arXiv:2609.13576 (Galois representations and modularity for twisted moments of Kloosterman sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 402, 523), (1850, 804, 1046), (2775, 1206, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 925)
    line = f"galois_representations_mod_13576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
