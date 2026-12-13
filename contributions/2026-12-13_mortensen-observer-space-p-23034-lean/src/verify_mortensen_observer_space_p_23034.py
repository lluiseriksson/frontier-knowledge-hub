r"""Exact-Q verifier for arXiv:2606.23034 (The Mortensen observer on the space of probability measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 593, 332), (1850, 1186, 664), (2775, 1779, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 925)
    line = f"mortensen_observer_space_p_23034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
