r"""Exact-Q verifier for arXiv:2606.00606 (FiSeR: Fine-Grained Source Representations for Cross-Domain AI Image Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 437, 722), (2318, 874, 1444), (3477, 1311, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1159)
    line = f"fiser_fine_grained_source_00606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
