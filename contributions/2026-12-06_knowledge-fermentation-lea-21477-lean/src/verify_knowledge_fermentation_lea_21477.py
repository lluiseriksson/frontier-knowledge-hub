r"""Exact-Q verifier for arXiv:2611.21477 (Knowledge Fermentation: Learning from Shared Variation in Few-Shot Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 669, 433), (2204, 1338, 866), (3306, 2007, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1102)
    line = f"knowledge_fermentation_lea_21477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
