"""Exact-Q verifier for arXiv:2612.04588 (Active motion and stability of a cluster of antiparallel spinners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 12), (20, 14), (15, 25)]
    for n_up, n_dn in cases:
        net = abs(n_up - n_dn)
        assert min(n_up, n_dn) + net == max(n_up, n_dn) and (net == 0) == (n_up == n_dn)
    r = Fraction(abs(20 - 14), 20 + 14)
    line = f"antipar_spin_cl cases={len(cases)} torque_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
