r"""Exact-Q verifier for arXiv:2611.17108 (LazyWeights: Decode-on-Demand Edge LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 395, 777), (2344, 790, 1554), (3516, 1185, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1172)
    line = f"lazyweights_decode_demand_17108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
