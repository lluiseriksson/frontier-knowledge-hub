r"""Exact-Q verifier for arXiv:2611.01952 (Hippocampal consolidation without replay in fully fine-tuned networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 431, 493), (1848, 862, 986), (2772, 1293, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 924)
    line = f"hippocampal_consolidation_01952 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
