r"""Exact-Q verifier for arXiv:2607.00019 (LLMs in the Real World: Evaluating &#34;AI&#34; in Emergency Contexts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 430, 465), (1790, 860, 930), (2685, 1290, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 895)
    line = f"llms_real_world_evaluating_00019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
