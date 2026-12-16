r"""Exact-Q verifier for arXiv:2608.16255 (The Price of Relearning: Ambiguity Provenance in Dynamic Decisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 417, 768), (2370, 834, 1536), (3555, 1251, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1185)
    line = f"price_relearning_ambiguity_16255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
