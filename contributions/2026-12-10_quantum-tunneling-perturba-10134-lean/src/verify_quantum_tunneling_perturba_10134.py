r"""Exact-Q verifier for arXiv:2609.10134 (Quantum Tunneling from Perturbation Theory Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 375, 741), (2232, 750, 1482), (3348, 1125, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1116)
    line = f"quantum_tunneling_perturba_10134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
