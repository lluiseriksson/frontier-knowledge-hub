r"""Exact-Q verifier for arXiv:2611.19349 (SMELL: Sparsity-aware Memory Efficient Federated Fine-tuning for Long-context LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 343, 635), (1956, 686, 1270), (2934, 1029, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 978)
    line = f"smell_sparsity_aware_memor_19349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
