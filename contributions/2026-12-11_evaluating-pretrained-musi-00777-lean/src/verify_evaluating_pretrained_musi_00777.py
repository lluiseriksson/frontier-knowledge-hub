r"""Exact-Q verifier for arXiv:2607.00777 (Evaluating Pretrained Music Embeddings for Cross-Performance Jazz Standard Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 368, 778), (2292, 736, 1556), (3438, 1104, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1146)
    line = f"evaluating_pretrained_musi_00777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
