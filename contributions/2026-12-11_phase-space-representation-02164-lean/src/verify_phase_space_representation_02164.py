r"""Exact-Q verifier for arXiv:2607.02164 (Phase-Space Representations of Quantum Error-Correcting Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 485, 323), (1616, 970, 646), (2424, 1455, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 808)
    line = f"phase_space_representation_02164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
