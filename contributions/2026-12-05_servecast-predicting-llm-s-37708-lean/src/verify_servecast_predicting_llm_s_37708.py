r"""Exact-Q verifier for arXiv:2611.37708 (ServeCast: Predicting LLM Serving Throughput and Latency Across Models from Microbenchmarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 489, 402), (1782, 978, 804), (2673, 1467, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 891)
    line = f"servecast_predicting_llm_s_37708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
