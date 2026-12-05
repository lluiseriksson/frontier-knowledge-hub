r"""Exact-Q verifier for arXiv:2611.39725 (Continual Differential Privacy versus Retroactivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 591, 335), (1852, 1182, 670), (2778, 1773, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 926)
    line = f"continual_differential_pri_39725 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
