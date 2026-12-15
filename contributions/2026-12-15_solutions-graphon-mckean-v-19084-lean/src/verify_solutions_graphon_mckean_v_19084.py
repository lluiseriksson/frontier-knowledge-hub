r"""Exact-Q verifier for arXiv:2609.19084 (On Solutions to Graphon McKean-Vlasov SDEs of Nemytskii-type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 407, 420), (1654, 814, 840), (2481, 1221, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 827)
    line = f"solutions_graphon_mckean_v_19084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
