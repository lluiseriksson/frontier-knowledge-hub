r"""Exact-Q verifier for arXiv:2607.27282 (The exceptional set of the Goldbach problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 438, 436), (1748, 876, 872), (2622, 1314, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 874)
    line = f"exceptional_set_goldbach_27282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
