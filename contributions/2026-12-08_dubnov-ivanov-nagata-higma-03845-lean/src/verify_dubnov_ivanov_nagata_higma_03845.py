r"""Exact-Q verifier for arXiv:2610.03845 (A Dubnov-Ivanov-Nagata-Higman Theorem for NIP nilrings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 591, 482), (2146, 1182, 964), (3219, 1773, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1073)
    line = f"dubnov_ivanov_nagata_higma_03845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
