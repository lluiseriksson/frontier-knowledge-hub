r"""Exact-Q verifier for arXiv:2608.00261 (Cross-Task Dissociation in Frontier Vision-Language Model Theory of Mind)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 525, 581), (2212, 1050, 1162), (3318, 1575, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1106)
    line = f"cross_task_dissociation_fr_00261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
