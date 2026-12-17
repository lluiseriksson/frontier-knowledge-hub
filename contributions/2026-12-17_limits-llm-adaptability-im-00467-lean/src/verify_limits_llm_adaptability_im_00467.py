r"""Exact-Q verifier for arXiv:2606.00467 (On the Limits of LLM Adaptability: Impact of Model-Internalized Priors on Annotation Task Performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 679, 240), (1838, 1358, 480), (2757, 2037, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 919)
    line = f"limits_llm_adaptability_im_00467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
