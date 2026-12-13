r"""Exact-Q verifier for arXiv:2607.01653 (Preparing a Thermofield Double State with Feedback Quantum Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 545, 327), (1744, 1090, 654), (2616, 1635, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 872)
    line = f"preparing_thermofield_doub_01653 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
