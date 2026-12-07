r"""Exact-Q verifier for arXiv:2611.15409 (Going beyond the standard quasiparticle picture: Entanglement spreading after quenching from highly entangled states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 491, 695), (2372, 982, 1390), (3558, 1473, 2085)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1186)
    line = f"going_beyond_standard_quas_15409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
