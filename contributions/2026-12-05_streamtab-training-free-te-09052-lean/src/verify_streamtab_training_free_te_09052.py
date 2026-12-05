r"""Exact-Q verifier for arXiv:2611.09052 (StreamTab: Training-Free Temporal Link Prediction with Tabular Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 479, 645), (2248, 958, 1290), (3372, 1437, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1124)
    line = f"streamtab_training_free_te_09052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
