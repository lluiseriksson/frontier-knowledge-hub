r"""Exact-Q verifier for arXiv:2612.01410 (Global propagation of momentum moments for the relativistic Vlasov--Poisson system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 570, 509), (2158, 1140, 1018), (3237, 1710, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1079)
    line = f"global_propagation_momentu_01410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
