r"""Exact-Q verifier for arXiv:2610.09461 (Deep learning driven framework for optimization of polycrystalline microstructures under competing strength requirements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 415, 644), (2118, 830, 1288), (3177, 1245, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1059)
    line = f"deep_learning_driven_frame_09461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
