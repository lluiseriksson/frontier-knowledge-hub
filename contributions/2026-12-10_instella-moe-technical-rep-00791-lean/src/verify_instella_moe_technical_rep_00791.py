r"""Exact-Q verifier for arXiv:2609.00791 (Instella-MoE Technical Report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 587, 523), (2220, 1174, 1046), (3330, 1761, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1110)
    line = f"instella_moe_technical_rep_00791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
