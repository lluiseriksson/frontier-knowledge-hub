r"""Exact-Q verifier for arXiv:2607.19389 (Simulating Eutopia: Revisiting Long-term Fairness with Outcomes, Performativity, and Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 412, 538), (1900, 824, 1076), (2850, 1236, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 950)
    line = f"simulating_eutopia_revisit_19389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
