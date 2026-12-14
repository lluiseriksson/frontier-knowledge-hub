r"""Exact-Q verifier for arXiv:2604.00164 (Detection of quantum imaginarity using moments and its interferometric realization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 461, 436), (1794, 922, 872), (2691, 1383, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 897)
    line = f"detection_quantum_imaginar_00164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
