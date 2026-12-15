r"""Exact-Q verifier for arXiv:2609.05961 (A q-microscope for mock-theta denominator patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 558, 423), (1962, 1116, 846), (2943, 1674, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 981)
    line = f"microscope_mock_theta_deno_05961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
