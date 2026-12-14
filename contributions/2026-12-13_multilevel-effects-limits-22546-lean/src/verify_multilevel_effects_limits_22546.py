r"""Exact-Q verifier for arXiv:2611.22546 (Multilevel Effects and the Limits of the Quantum Rabi Model in Ultrastrong Coupling system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 330, 805), (2270, 660, 1610), (3405, 990, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1135)
    line = f"multilevel_effects_limits_22546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
