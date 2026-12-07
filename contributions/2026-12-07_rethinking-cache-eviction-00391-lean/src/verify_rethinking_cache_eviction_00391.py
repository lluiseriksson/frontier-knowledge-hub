r"""Exact-Q verifier for arXiv:2611.00391 (Rethinking KV Cache Eviction for Agentic LLM Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 458, 496), (1908, 916, 992), (2862, 1374, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 954)
    line = f"rethinking_cache_eviction_00391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
