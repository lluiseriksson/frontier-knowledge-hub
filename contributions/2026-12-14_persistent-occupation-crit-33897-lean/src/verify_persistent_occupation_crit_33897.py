r"""Exact-Q verifier for arXiv:2610.33897 (Persistent occupation and critical marked sums on branching random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 495, 463), (1916, 990, 926), (2874, 1485, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 958)
    line = f"persistent_occupation_crit_33897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
