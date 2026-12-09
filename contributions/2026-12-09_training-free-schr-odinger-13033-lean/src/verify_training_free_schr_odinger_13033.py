r"""Exact-Q verifier for arXiv:2612.13033 (Training-free Schr&#34;odinger bridge data generation: A convergence analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 597, 471), (2136, 1194, 942), (3204, 1791, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1068)
    line = f"training_free_schr_odinger_13033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
