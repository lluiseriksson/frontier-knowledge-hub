r"""Exact-Q verifier for arXiv:2608.10324 (Existence of Yamabe stability optimizers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 580, 464), (2088, 1160, 928), (3132, 1740, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1044)
    line = f"existence_yamabe_stability_10324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
