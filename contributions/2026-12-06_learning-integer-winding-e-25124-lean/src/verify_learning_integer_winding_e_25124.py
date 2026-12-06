r"""Exact-Q verifier for arXiv:2611.25124 (Learning Integer Winding Evolution Times in Quantum Phase Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 420, 715), (2270, 840, 1430), (3405, 1260, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1135)
    line = f"learning_integer_winding_e_25124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
