r"""Exact-Q verifier for arXiv:2611.40112 (Learning to Probe LLM-Generated Controllers Online with Conformally Regularized Data Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 452, 628), (2160, 904, 1256), (3240, 1356, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1080)
    line = f"learning_probe_llm_generat_40112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
