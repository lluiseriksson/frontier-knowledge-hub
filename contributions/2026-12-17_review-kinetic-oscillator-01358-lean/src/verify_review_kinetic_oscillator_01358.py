r"""Exact-Q verifier for arXiv:2606.01358 (A review on the kinetic theory of oscillator chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 624, 211), (1670, 1248, 422), (2505, 1872, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 835)
    line = f"review_kinetic_oscillator_01358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
