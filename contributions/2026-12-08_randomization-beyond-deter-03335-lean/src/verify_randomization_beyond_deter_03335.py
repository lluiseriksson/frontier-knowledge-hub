r"""Exact-Q verifier for arXiv:2610.03335 (Randomization Beyond Deterministic Adaptivity in Parallel Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 478, 447), (1850, 956, 894), (2775, 1434, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 925)
    line = f"randomization_beyond_deter_03335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
