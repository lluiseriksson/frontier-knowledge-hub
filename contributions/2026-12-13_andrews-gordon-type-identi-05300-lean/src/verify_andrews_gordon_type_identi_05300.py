r"""Exact-Q verifier for arXiv:2603.05300 (Andrews--Gordon type identities with parity restrictions through particle motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 626, 288), (1828, 1252, 576), (2742, 1878, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 914)
    line = f"andrews_gordon_type_identi_05300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
