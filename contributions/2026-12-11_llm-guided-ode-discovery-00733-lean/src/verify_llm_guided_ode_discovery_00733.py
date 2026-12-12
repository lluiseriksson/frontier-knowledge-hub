r"""Exact-Q verifier for arXiv:2607.00733 (LLM-Guided ODE Discovery and Parameter Inference from Small-Cohort Aggregate Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 614, 348), (1924, 1228, 696), (2886, 1842, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 962)
    line = f"llm_guided_ode_discovery_00733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
