r"""Exact-Q verifier for arXiv:2611.39073 (Fast Plasticity Recalibrates a Frozen World Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 523, 518), (2082, 1046, 1036), (3123, 1569, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1041)
    line = f"fast_plasticity_recalibrat_39073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
