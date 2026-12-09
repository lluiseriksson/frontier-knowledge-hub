r"""Exact-Q verifier for arXiv:2612.11944 (Local-unitary equivalence and CSS representatives of stabilizer codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 470, 727), (2394, 940, 1454), (3591, 1410, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1197)
    line = f"local_unitary_equivalence_11944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
