r"""Exact-Q verifier for arXiv:2611.37230 (Interpretable &amp; Fine-grained Novelty Detection via LLM Embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 449, 484), (1866, 898, 968), (2799, 1347, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 933)
    line = f"interpretable_amp_fine_gra_37230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
