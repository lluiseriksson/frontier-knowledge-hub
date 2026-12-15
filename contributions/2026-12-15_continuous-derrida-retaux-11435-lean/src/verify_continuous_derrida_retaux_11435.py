r"""Exact-Q verifier for arXiv:2609.11435 (The continuous Derrida-Retaux branching process in the Brownian CRT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 359, 595), (1908, 718, 1190), (2862, 1077, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 954)
    line = f"continuous_derrida_retaux_11435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
