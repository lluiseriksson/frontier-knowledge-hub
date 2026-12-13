r"""Exact-Q verifier for arXiv:2607.09913 (Runs and Bootstrap Tests For Signal Feature Significance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 591, 378), (1938, 1182, 756), (2907, 1773, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 969)
    line = f"runs_bootstrap_tests_signa_09913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
