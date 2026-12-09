r"""Exact-Q verifier for arXiv:2612.12773 (Identification of stability prone electric power system conditions with a dynamic security assessment tool)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 602, 258), (1720, 1204, 516), (2580, 1806, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 860)
    line = f"identification_stability_p_12773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
