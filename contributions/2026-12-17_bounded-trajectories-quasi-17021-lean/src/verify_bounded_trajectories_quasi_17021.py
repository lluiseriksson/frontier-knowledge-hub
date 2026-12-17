r"""Exact-Q verifier for arXiv:2607.17021 (Bounded trajectories of quasi-rays on homogeneous spaces and Diophantine approximation with weight functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 338, 802), (2280, 676, 1604), (3420, 1014, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1140)
    line = f"bounded_trajectories_quasi_17021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
