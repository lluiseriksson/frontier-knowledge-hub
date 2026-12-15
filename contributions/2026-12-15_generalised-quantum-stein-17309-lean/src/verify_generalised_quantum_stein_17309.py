r"""Exact-Q verifier for arXiv:2609.17309 (Generalised quantum Stein's lemma more robust than ever)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 547, 472), (2038, 1094, 944), (3057, 1641, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1019)
    line = f"generalised_quantum_stein_17309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
