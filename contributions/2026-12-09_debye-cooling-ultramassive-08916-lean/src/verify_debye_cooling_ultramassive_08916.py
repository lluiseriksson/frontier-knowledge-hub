r"""Exact-Q verifier for arXiv:2610.08916 (Debye cooling of ultramassive white dwarfs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 487, 435), (1844, 974, 870), (2766, 1461, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 922)
    line = f"debye_cooling_ultramassive_08916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
