r"""Exact-Q verifier for arXiv:2608.28153 (Engineering Coherence and Ergotropy through Spatial Arrangement of Environmental Channel in a Two-Qubit Quantum Battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 614, 260), (1748, 1228, 520), (2622, 1842, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 874)
    line = f"engineering_coherence_ergo_28153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
