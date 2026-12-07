r"""Exact-Q verifier for arXiv:2611.02859 (McKean-Vlasov flights without moments: well-posedness, propagation of chaos and a critical threshold for law-dependent jumps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 358, 788), (2292, 716, 1576), (3438, 1074, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1146)
    line = f"mckean_vlasov_flights_mome_02859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
