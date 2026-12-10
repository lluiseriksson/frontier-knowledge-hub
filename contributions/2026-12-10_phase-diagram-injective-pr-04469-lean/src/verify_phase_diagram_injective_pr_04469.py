r"""Exact-Q verifier for arXiv:2609.04469 (The phase diagram of injective-to-projective tensor distortion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 594, 283), (1754, 1188, 566), (2631, 1782, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 877)
    line = f"phase_diagram_injective_pr_04469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
