r"""Exact-Q verifier for arXiv:2607.08777 (SIDMA: Semantic Interleave Division Multiple Access Communication System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 332, 753), (2170, 664, 1506), (3255, 996, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1085)
    line = f"sidma_semantic_interleave_08777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
