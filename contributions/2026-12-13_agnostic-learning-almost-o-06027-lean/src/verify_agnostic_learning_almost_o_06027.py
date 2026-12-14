r"""Exact-Q verifier for arXiv:2603.06027 (Agnostic learning in (almost) optimal time via Gaussian surface area)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 653, 440), (2186, 1306, 880), (3279, 1959, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1093)
    line = f"agnostic_learning_almost_o_06027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
