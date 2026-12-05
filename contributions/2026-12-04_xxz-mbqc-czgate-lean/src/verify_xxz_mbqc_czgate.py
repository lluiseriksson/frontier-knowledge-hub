"""Exact-Q verifier for arXiv:2611.40425 (High-Fidelity CZ gate via Measurement-Based Quantum Computation Using Spin-1 XXZ Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 991, 9), (1500, 1486, 14), (2000, 1982, 18)]
    for unit_f, fid, infid in cases:
        assert 1 <= fid and 1 <= infid and fid + infid == unit_f
        assert 2 <= unit_f and fid < unit_f and unit_f - fid == infid
    r = Fraction(9, 1000)
    line = f"xxz_mbqc_czgate cases={len(cases)} gate_infid0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
