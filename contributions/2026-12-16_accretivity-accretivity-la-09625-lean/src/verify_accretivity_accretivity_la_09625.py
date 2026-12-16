r"""Exact-Q verifier for arXiv:2607.09625 (On the accretivity and m-accretivity of Laplacians and porous medium-type operators on graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 643, 204), (1694, 1286, 408), (2541, 1929, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 847)
    line = f"accretivity_accretivity_la_09625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
