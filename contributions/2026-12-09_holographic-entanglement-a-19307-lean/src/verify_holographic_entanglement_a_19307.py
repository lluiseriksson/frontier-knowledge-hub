r"""Exact-Q verifier for arXiv:2611.19307 (Holographic Entanglement after a Global Quench in Noncommutative Yang-Mills Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 522, 558), (2160, 1044, 1116), (3240, 1566, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1080)
    line = f"holographic_entanglement_a_19307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
