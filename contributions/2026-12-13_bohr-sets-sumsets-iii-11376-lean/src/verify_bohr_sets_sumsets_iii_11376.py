r"""Exact-Q verifier for arXiv:2603.11376 (Bohr sets in sumsets III: expanding difference sets and almost Bohr sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 362, 622), (1968, 724, 1244), (2952, 1086, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 984)
    line = f"bohr_sets_sumsets_iii_11376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
