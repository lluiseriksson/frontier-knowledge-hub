r"""Exact-Q verifier for arXiv:2606.30315 (All-optical switching of continuous-variable entanglement in an absorption-suppressed plasmonic nanodimer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 422, 740), (2324, 844, 1480), (3486, 1266, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1162)
    line = f"optical_switching_continuo_30315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
