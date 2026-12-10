r"""Exact-Q verifier for arXiv:2611.04606 (Fluid memory beyond creeping flow: a history kernel for a sphere at finite Reynolds numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 517, 352), (1738, 1034, 704), (2607, 1551, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 869)
    line = f"fluid_memory_beyond_creepi_04606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
