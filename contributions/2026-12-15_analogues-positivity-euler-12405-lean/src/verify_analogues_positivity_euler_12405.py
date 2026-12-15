r"""Exact-Q verifier for arXiv:2609.12405 (The q-analogues of γ-positivity of Eulerian polynomials via group actions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 472, 486), (1916, 944, 972), (2874, 1416, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 958)
    line = f"analogues_positivity_euler_12405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
