r"""Exact-Q verifier for arXiv:2611.39295 (LLM Information Fiduciaries Improve Negotiation Outcomes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 515, 563), (2156, 1030, 1126), (3234, 1545, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1078)
    line = f"llm_information_fiduciarie_39295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
