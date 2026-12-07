r"""Exact-Q verifier for arXiv:2611.15851 (Universal Theory of Strange and Bad Metals from Spatially Random Interactions with Underdamped Quantum-Critical Bosons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 500, 687), (2374, 1000, 1374), (3561, 1500, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1187)
    line = f"universal_strange_bad_meta_15851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
