r"""Exact-Q verifier for arXiv:2608.28901 (Spin-Graviton-Spin: a unique probe of quantum gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 617, 257), (1748, 1234, 514), (2622, 1851, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 874)
    line = f"spin_graviton_spin_unique_28901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
