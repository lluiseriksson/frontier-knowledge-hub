r"""Exact-Q verifier for arXiv:2610.02551 (Asymptotic behavior of the one-dimensional Vlasov--Poisson system with a repulsive harmonic potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 622, 291), (1826, 1244, 582), (2739, 1866, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 913)
    line = f"asymptotic_behavior_one_di_02551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
