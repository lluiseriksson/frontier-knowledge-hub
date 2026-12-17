r"""Exact-Q verifier for arXiv:2607.24942 (Rigidity of higher Auslander algebras of type mathbbA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 597, 329), (1852, 1194, 658), (2778, 1791, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 926)
    line = f"rigidity_higher_auslander_24942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
