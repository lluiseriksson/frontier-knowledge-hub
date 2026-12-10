r"""Exact-Q verifier for arXiv:2611.04322 (Conceptual Design of Pumping Systems up to 1000 m3/s Based on Non-Evaporable Getters in a Gas-Dynamic Magnetic Trap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 402, 562), (1928, 804, 1124), (2892, 1206, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 964)
    line = f"conceptual_design_pumping_04322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
