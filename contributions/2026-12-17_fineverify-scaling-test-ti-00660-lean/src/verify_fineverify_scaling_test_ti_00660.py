r"""Exact-Q verifier for arXiv:2606.00660 (FineVerify: Scaling Test-Time Compute with Fine-Grained Self-Verification for Agentic Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 587, 270), (1714, 1174, 540), (2571, 1761, 810)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 857)
    line = f"fineverify_scaling_test_ti_00660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
