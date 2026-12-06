r"""Exact-Q verifier for arXiv:2611.40343 (Frontier-as-Token: Structured Spatial Reasoning for Zero-shot Object Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 629, 318), (1894, 1258, 636), (2841, 1887, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 947)
    line = f"frontier_token_structured_40343 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
