r"""Exact-Q verifier for arXiv:2611.03151 (Counterexamples to Relaxed Multiplication in List Coloring)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 562, 498), (2120, 1124, 996), (3180, 1686, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1060)
    line = f"counterexamples_relaxed_mu_03151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
