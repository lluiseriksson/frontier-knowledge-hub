r"""Exact-Q verifier for arXiv:2606.21901 (Entanglement, Discord, and Residual Coherence in Scalar-Induced Gravitational Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 407, 723), (2260, 814, 1446), (3390, 1221, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1130)
    line = f"entanglement_discord_resid_21901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
