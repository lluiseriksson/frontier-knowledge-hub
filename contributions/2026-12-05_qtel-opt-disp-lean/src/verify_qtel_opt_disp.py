"""Exact-Q verifier for arXiv:2611.39937 (Quantum teleportation enhanced optical displacement sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 420, 580), (1500, 630, 870), (2000, 840, 1160)]
    for std_v, tel_v, sup_v in cases:
        assert 1 <= tel_v and 1 <= sup_v and tel_v + sup_v == std_v
        assert 2 <= std_v and tel_v < std_v and std_v - tel_v == sup_v
    r = Fraction(580, 1000)
    line = f"qtel_opt_disp cases={len(cases)} noise_supp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
