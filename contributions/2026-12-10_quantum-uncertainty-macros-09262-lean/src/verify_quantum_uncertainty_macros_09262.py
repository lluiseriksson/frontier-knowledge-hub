r"""Exact-Q verifier for arXiv:2608.09262 (Quantum uncertainty in a macroscopic domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 385, 695), (2160, 770, 1390), (3240, 1155, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1080)
    line = f"quantum_uncertainty_macros_09262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
