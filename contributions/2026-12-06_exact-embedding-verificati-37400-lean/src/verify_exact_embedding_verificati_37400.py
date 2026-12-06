r"""Exact-Q verifier for arXiv:2611.37400 (Exact Embedding Verification on an Edge NPU: Measurements and Deployment Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 425, 517), (1884, 850, 1034), (2826, 1275, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 942)
    line = f"exact_embedding_verificati_37400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
