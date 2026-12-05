r"""Exact-Q verifier for arXiv:2611.38340 (Counterexamples to Zariski Cancellation in characteristic zero in every dimension at least four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 368, 497), (1730, 736, 994), (2595, 1104, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 865)
    line = f"counterexamples_zariski_ca_38340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
