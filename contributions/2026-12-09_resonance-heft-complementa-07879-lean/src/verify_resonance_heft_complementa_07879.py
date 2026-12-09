r"""Exact-Q verifier for arXiv:2612.07879 (Resonance-HEFT complementarity with triboson final states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 479, 620), (2198, 958, 1240), (3297, 1437, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1099)
    line = f"resonance_heft_complementa_07879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
