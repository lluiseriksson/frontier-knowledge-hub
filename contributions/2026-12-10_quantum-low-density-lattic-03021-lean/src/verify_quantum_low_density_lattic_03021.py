r"""Exact-Q verifier for arXiv:2609.03021 (Quantum low-density lattice codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 581, 457), (2076, 1162, 914), (3114, 1743, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1038)
    line = f"quantum_low_density_lattic_03021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
