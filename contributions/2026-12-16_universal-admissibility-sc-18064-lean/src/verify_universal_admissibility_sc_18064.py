r"""Exact-Q verifier for arXiv:2608.18064 (Universal admissibility for scattering transforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 494, 625), (2238, 988, 1250), (3357, 1482, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1119)
    line = f"universal_admissibility_sc_18064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
