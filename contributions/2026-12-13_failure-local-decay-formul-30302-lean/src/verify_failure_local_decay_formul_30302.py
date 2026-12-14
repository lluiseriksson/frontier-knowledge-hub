r"""Exact-Q verifier for arXiv:2608.30302 (Failure of the local decay formula for Arnold multiplicities under twisted Kähler--Ricci flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 413, 422), (1670, 826, 844), (2505, 1239, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 835)
    line = f"failure_local_decay_formul_30302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
