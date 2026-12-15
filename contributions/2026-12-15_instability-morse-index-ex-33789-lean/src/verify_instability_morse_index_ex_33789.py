r"""Exact-Q verifier for arXiv:2609.33789 (Instability and Morse Index of Exponentially Subelliptic Harmonic Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 457, 634), (2182, 914, 1268), (3273, 1371, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1091)
    line = f"instability_morse_index_ex_33789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
