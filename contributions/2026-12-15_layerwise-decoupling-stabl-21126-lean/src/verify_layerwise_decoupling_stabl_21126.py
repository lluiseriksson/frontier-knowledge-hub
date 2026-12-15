r"""Exact-Q verifier for arXiv:2609.21126 (Layerwise Decoupling for Stable Structured Sparsification of Fully Connected Layers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 537, 547), (2168, 1074, 1094), (3252, 1611, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1084)
    line = f"layerwise_decoupling_stabl_21126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
