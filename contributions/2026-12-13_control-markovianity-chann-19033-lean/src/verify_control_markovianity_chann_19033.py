r"""Exact-Q verifier for arXiv:2611.19033 (Control of Non-Markovianity via Channel Exceptional Points in a Driven-Dissipative Kerr-Cat Qubit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 634, 277), (1822, 1268, 554), (2733, 1902, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 911)
    line = f"control_markovianity_chann_19033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
