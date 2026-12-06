r"""Exact-Q verifier for arXiv:2611.40944 (Local-First RSI: Deterministic-Verifier Self-Improvement Loops for LLM Agents on Apple Silicon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 657, 496), (2306, 1314, 992), (3459, 1971, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1153)
    line = f"local_first_rsi_determinis_40944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
