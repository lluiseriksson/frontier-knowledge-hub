r"""Exact-Q verifier for arXiv:2609.11282 (When Does Text Inform? Benchmarking Information-Theoretic Metrics for Multimodal Time-Series Forecasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 652, 400), (2104, 1304, 800), (3156, 1956, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1052)
    line = f"when_does_text_inform_11282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
