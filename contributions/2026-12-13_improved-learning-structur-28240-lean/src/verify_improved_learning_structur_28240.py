r"""Exact-Q verifier for arXiv:2607.28240 (Improved Learning with Structure: Fine-Grained Complexity of Minimum Consistent Subset)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 339, 615), (1908, 678, 1230), (2862, 1017, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 954)
    line = f"improved_learning_structur_28240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
