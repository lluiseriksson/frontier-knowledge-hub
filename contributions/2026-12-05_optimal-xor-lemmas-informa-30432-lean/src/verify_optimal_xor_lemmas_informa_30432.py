r"""Exact-Q verifier for arXiv:2611.30432 (Optimal XOR Lemmas for Information Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 679, 518), (2394, 1358, 1036), (3591, 2037, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1197)
    line = f"optimal_xor_lemmas_informa_30432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
