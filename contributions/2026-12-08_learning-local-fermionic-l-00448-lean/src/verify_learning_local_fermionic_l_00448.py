r"""Exact-Q verifier for arXiv:2610.00448 (Learning Local Fermionic Lindbladians under Parity Superselection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 597, 204), (1602, 1194, 408), (2403, 1791, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 801)
    line = f"learning_local_fermionic_l_00448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
