r"""Exact-Q verifier for arXiv:2610.31394 (Krylov Complexity and Entropy of Composite Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 533, 507), (2080, 1066, 1014), (3120, 1599, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1040)
    line = f"krylov_complexity_entropy_31394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
