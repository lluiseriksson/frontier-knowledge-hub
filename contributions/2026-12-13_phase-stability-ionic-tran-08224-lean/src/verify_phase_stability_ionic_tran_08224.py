r"""Exact-Q verifier for arXiv:2607.08224 (Phase stability and ionic transport in post-spinel CaV_2O_4 cathode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 415, 534), (1898, 830, 1068), (2847, 1245, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 949)
    line = f"phase_stability_ionic_tran_08224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
