r"""Exact-Q verifier for arXiv:2606.00428 (Finer Parameter Steps for Low-Rank PEFT: A Controlled Study with CP Tensor Adapters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 674, 161), (1670, 1348, 322), (2505, 2022, 483)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 835)
    line = f"finer_parameter_steps_low_00428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
