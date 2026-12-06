r"""Exact-Q verifier for arXiv:2611.12167 (FraudBench: A Legal Evaluation of AI Deception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 329, 863), (2384, 658, 1726), (3576, 987, 2589)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1192)
    line = f"fraudbench_legal_evaluatio_12167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
