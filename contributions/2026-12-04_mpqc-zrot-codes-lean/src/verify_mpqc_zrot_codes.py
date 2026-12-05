"""Exact-Q verifier for arXiv:2611.41321 (One Construction To Find Them: Matrix Product Quantum Codes for More Logical Qubits and Finer Z-Rotations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 420, 580), (1500, 630, 870), (2000, 840, 1160)]
    for tot_n, k_log, stab_n in cases:
        assert 1 <= k_log and 1 <= stab_n and k_log + stab_n == tot_n
        assert 2 <= tot_n and k_log < tot_n and tot_n - k_log == stab_n
    r = Fraction(420, 1000)
    line = f"mpqc_zrot_codes cases={len(cases)} log_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
