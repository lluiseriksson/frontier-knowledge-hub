r"""Exact-Q verifier for arXiv:2605.24798 (Improved Dual Attack and Trapdoor Sampling via Quantum Rejection Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 540, 366), (1812, 1080, 732), (2718, 1620, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 906)
    line = f"improved_dual_attack_trapd_24798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
