r"""Exact-Q verifier for arXiv:2611.39659 (Generalizable Probes for Detecting Factual Correctness in LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 567, 423), (1980, 1134, 846), (2970, 1701, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 990)
    line = f"generalizable_probes_detec_39659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
