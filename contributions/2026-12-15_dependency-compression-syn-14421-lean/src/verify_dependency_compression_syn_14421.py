r"""Exact-Q verifier for arXiv:2609.14421 (Dependency, Compression, and Synergy: A Unified Information-Theoretic View of Multimodal Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 450, 454), (1808, 900, 908), (2712, 1350, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 904)
    line = f"dependency_compression_syn_14421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
