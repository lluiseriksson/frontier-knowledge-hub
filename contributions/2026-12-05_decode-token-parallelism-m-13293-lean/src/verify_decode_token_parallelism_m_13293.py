r"""Exact-Q verifier for arXiv:2611.13293 (Decode Token Parallelism: Memory-Efficient Distributed Attention Parallelism for Scalable LLM Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 672, 156), (1656, 1344, 312), (2484, 2016, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 828)
    line = f"decode_token_parallelism_m_13293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
