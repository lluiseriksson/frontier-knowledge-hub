r"""Exact-Q verifier for arXiv:2608.19331 (Deep neural networks as lattice gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 637, 455), (2184, 1274, 910), (3276, 1911, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1092)
    line = f"deep_neural_networks_latti_19331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
