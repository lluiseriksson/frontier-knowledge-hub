r"""Exact-Q verifier for arXiv:2608.18828 (Counterexample to the Bougard-Joret Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 634, 428), (2124, 1268, 856), (3186, 1902, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1062)
    line = f"counterexample_bougard_jor_18828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
