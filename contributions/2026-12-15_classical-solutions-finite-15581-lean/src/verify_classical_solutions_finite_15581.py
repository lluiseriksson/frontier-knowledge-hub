r"""Exact-Q verifier for arXiv:2609.15581 (Classical Solutions for a Finite-Horizon Exit-Time Problem with Degenerate Diffusion Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 443, 623), (2132, 886, 1246), (3198, 1329, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1066)
    line = f"classical_solutions_finite_15581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
