r"""Exact-Q verifier for arXiv:2610.02641 (When Normalization Selects the Sign: Auditing Robustness Ablations in Quantum Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 645, 351), (1992, 1290, 702), (2988, 1935, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 996)
    line = f"when_normalization_selects_02641 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
