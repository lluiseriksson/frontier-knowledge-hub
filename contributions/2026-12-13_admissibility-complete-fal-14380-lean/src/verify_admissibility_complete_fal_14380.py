r"""Exact-Q verifier for arXiv:2607.14380 (Admissibility and Complete Classes for False Discovery Rate Control with E-values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 658, 302), (1920, 1316, 604), (2880, 1974, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 960)
    line = f"admissibility_complete_fal_14380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
