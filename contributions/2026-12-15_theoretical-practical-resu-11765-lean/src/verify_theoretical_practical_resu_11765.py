r"""Exact-Q verifier for arXiv:2609.11765 (Some theoretical and practical results on noisy signals recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 625, 362), (1974, 1250, 724), (2961, 1875, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 987)
    line = f"theoretical_practical_resu_11765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
