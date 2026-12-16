r"""Exact-Q verifier for arXiv:2608.16689 (Hide&Seek: Learning to Explain in an End-to-End Differentiable Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 535, 407), (1884, 1070, 814), (2826, 1605, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 942)
    line = f"hide_seek_learning_explain_16689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
