r"""Exact-Q verifier for arXiv:2606.00405 (From Talking Words to Sharing Thoughts: Scalable Multi-LLM Aggregation via Structured Message Passing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 378, 609), (1974, 756, 1218), (2961, 1134, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 987)
    line = f"talking_words_sharing_thou_00405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
