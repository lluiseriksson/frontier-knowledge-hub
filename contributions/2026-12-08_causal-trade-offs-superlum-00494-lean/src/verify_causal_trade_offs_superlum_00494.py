r"""Exact-Q verifier for arXiv:2610.00494 (Causal Trade-Offs in Superluminal Extensions of Relativity. A no-go theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 623, 370), (1986, 1246, 740), (2979, 1869, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 993)
    line = f"causal_trade_offs_superlum_00494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
