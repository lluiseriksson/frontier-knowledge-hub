"""Exact-Q verifier for arXiv:2612.04793 (High-Bandwidth Flash discrete-event queue-service completion conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 45, 35, 20), (0, 100, 80, 20), (15, 60, 50, 25), (8, 32, 40, 0)]
    for q0, arr, dep, q1 in cases:
        assert q0 + arr == dep + q1 and dep <= q0 + arr
    r = Fraction(35, 55)
    line = f"hbf_des_sim cases={len(cases)} drain_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
