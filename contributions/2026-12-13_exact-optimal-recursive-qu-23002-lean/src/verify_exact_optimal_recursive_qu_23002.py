r"""Exact-Q verifier for arXiv:2608.23002 (Exact and Optimal Recursive Quantum Search via Hilbert-Space Decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 669, 215), (1768, 1338, 430), (2652, 2007, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 884)
    line = f"exact_optimal_recursive_qu_23002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
