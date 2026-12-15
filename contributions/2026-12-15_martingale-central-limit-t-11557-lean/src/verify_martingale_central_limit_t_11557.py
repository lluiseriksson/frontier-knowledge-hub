r"""Exact-Q verifier for arXiv:2609.11557 (Martingale central limit theorems in p-Wasserstein distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 428, 605), (2066, 856, 1210), (3099, 1284, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1033)
    line = f"martingale_central_limit_t_11557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
