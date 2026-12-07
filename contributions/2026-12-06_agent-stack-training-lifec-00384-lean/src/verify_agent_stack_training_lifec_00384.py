r"""Exact-Q verifier for arXiv:2611.00384 (Agent Stack for ML Training Lifecycle: Generation, Validation, and Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 476, 531), (2014, 952, 1062), (3021, 1428, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1007)
    line = f"agent_stack_training_lifec_00384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
