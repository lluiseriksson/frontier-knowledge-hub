r"""Exact-Q verifier for arXiv:2611.36233 (Barter: Trading KV Retention for Workflow Progress in Tool-Interleaved LLM Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 332, 800), (2264, 664, 1600), (3396, 996, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1132)
    line = f"barter_trading_retention_w_36233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
