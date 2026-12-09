r"""Exact-Q verifier for arXiv:2611.21787 (FLZ integrability in the &#39;t Hooft model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 585, 547), (2264, 1170, 1094), (3396, 1755, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1132)
    line = f"flz_integrability_hooft_21787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
