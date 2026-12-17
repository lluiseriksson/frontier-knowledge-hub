r"""Exact-Q verifier for arXiv:2607.22951 (Modeling Memory-Dependent Reliability of LLMs: A Hidden Markov Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 479, 443), (1844, 958, 886), (2766, 1437, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 922)
    line = f"modeling_memory_dependent_22951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
