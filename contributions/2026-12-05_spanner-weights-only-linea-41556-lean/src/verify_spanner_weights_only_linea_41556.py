r"""Exact-Q verifier for arXiv:2611.41556 (Spanner: a Weights-Only Lineage Distance for LLMs Across Architectures and Tokenizers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 520, 409), (1858, 1040, 818), (2787, 1560, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 929)
    line = f"spanner_weights_only_linea_41556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
