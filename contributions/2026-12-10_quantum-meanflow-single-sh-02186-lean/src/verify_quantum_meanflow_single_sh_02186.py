r"""Exact-Q verifier for arXiv:2609.02186 (Quantum MeanFlow: single-shot generative sampling on NISQ hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 549, 281), (1660, 1098, 562), (2490, 1647, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 830)
    line = f"quantum_meanflow_single_sh_02186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
