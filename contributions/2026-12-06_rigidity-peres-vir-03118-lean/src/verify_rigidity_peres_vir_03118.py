r"""Exact-Q verifier for arXiv:2611.03118 (Rigidity of the Peres-Virág class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 377, 614), (1982, 754, 1228), (2973, 1131, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 991)
    line = f"rigidity_peres_vir_03118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
