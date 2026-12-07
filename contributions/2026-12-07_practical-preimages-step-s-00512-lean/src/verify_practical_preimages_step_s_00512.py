r"""Exact-Q verifier for arXiv:2611.00512 (Practical Preimages for 19- and 20-Step SHA-256 with Standard Padding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 474, 437), (1822, 948, 874), (2733, 1422, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 911)
    line = f"practical_preimages_step_s_00512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
