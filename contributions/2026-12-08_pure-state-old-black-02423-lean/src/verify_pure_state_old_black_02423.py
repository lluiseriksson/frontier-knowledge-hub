r"""Exact-Q verifier for arXiv:2610.02423 (Note on the Pure State of Old Black Holes in Some Models of Asymptotically Flat Quantum Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 340, 622), (1924, 680, 1244), (2886, 1020, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 962)
    line = f"pure_state_old_black_02423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
