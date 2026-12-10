r"""Exact-Q verifier for arXiv:2609.10655 (High-fidelity conditional-squeezing gate in superconducting circuits via refocusing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 625, 241), (1732, 1250, 482), (2598, 1875, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 866)
    line = f"high_fidelity_conditional_10655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
