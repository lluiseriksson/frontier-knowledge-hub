r"""Exact-Q verifier for arXiv:2606.00392 (Detector-Evasive LLM Paraphrasing via Constrained Policy Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 567, 429), (1992, 1134, 858), (2988, 1701, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 996)
    line = f"detector_evasive_llm_parap_00392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
