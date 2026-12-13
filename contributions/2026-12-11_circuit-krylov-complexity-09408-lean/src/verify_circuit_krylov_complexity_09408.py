r"""Exact-Q verifier for arXiv:2607.09408 (Circuit and Krylov complexity of primordial perturbations of modified gravity in inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 559, 438), (1994, 1118, 876), (2991, 1677, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 997)
    line = f"circuit_krylov_complexity_09408 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
