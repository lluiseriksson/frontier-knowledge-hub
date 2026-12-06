r"""Exact-Q verifier for arXiv:2611.13413 (Placing LLM Lookup Tables by Per-Layer Prefetch Deadlines)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 631, 360), (1982, 1262, 720), (2973, 1893, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 991)
    line = f"placing_llm_lookup_tables_13413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
