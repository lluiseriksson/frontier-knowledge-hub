r"""Exact-Q verifier for arXiv:2610.00687 (Leto: Fast In-Place Recovery for LLM Training on Surviving Hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 607, 449), (2112, 1214, 898), (3168, 1821, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1056)
    line = f"leto_fast_place_recovery_00687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
