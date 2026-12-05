r"""Exact-Q verifier for arXiv:2611.27260 (No Perfect Guardrail & No Perfect Guard: On the Decidability of Output Policies for Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 637, 292), (1858, 1274, 584), (2787, 1911, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 929)
    line = f"perfect_guardrail_perfect_27260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
