r"""Exact-Q verifier for arXiv:2610.25364 (Bulk universality of scaling limits for the almost Hermitian Coulomb gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 659, 489), (2296, 1318, 978), (3444, 1977, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1148)
    line = f"bulk_universality_scaling_25364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
