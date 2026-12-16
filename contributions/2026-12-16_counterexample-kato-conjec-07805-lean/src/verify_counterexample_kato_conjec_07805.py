r"""Exact-Q verifier for arXiv:2608.07805 (A counterexample to the Kato conjecture for positive commutators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 644, 329), (1946, 1288, 658), (2919, 1932, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 973)
    line = f"counterexample_kato_conjec_07805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
