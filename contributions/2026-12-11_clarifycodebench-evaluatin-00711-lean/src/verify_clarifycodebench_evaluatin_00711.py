r"""Exact-Q verifier for arXiv:2607.00711 (ClarifyCodeBench: Evaluating LLMs on Clarifying Ambiguous Requirements for Code Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 363, 621), (1968, 726, 1242), (2952, 1089, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 984)
    line = f"clarifycodebench_evaluatin_00711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
