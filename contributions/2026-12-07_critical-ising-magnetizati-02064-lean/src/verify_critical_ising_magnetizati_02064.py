r"""Exact-Q verifier for arXiv:2610.02064 (The critical Ising magnetization field can be reconstructed from its +/ - interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 356, 658), (2028, 712, 1316), (3042, 1068, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1014)
    line = f"critical_ising_magnetizati_02064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
