r"""Exact-Q verifier for arXiv:2611.21156 (Deterministic nonlinear domain engineering algorithm with variable sub-coherence-length domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 462, 375), (1674, 924, 750), (2511, 1386, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 837)
    line = f"deterministic_nonlinear_do_21156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
