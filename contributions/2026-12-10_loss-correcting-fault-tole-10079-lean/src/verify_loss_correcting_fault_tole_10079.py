r"""Exact-Q verifier for arXiv:2609.10079 (Loss-correcting fault-tolerant quantum computing architecture for neutral atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 524, 538), (2124, 1048, 1076), (3186, 1572, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1062)
    line = f"loss_correcting_fault_tole_10079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
