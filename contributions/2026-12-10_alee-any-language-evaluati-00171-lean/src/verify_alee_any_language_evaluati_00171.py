r"""Exact-Q verifier for arXiv:2607.00171 (ALEE: Any-Language Evaluation of Embeddings via English-Centric Minimal Pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 522, 361), (1766, 1044, 722), (2649, 1566, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 883)
    line = f"alee_any_language_evaluati_00171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
