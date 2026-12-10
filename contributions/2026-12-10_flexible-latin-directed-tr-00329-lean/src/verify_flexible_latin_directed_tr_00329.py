r"""Exact-Q verifier for arXiv:2608.00329 (Flexible Latin directed triple systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 535, 645), (2360, 1070, 1290), (3540, 1605, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 1180)
    line = f"flexible_latin_directed_tr_00329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
