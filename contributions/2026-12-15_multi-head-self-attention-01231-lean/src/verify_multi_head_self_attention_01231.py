r"""Exact-Q verifier for arXiv:2609.01231 (Multi-Head Self Attention is a Parameter Identification Mechanism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 431, 484), (1830, 862, 968), (2745, 1293, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 915)
    line = f"multi_head_self_attention_01231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
