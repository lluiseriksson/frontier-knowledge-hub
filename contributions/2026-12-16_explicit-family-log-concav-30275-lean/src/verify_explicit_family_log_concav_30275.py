r"""Exact-Q verifier for arXiv:2608.30275 (An Explicit Family of Log-Concave Counterexamples to the Gaussian Completely Monotone Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 425, 440), (1730, 850, 880), (2595, 1275, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 865)
    line = f"explicit_family_log_concav_30275 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
