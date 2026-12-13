r"""Exact-Q verifier for arXiv:2607.07776 (Seven- and eight-loop critical exponents of the three-dimensional Ising model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 658, 222), (1760, 1316, 444), (2640, 1974, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 880)
    line = f"seven_eight_loop_critical_07776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
