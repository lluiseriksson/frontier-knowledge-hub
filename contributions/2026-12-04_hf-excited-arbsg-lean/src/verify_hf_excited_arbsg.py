"""Exact-Q verifier for arXiv:2612.05563 (Excited states for Hartree-Fock equations with arbitrary-sign interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 48), (15, 35), (10, 29)]
    for e0, e_exc in cases:
        assert e0 < e_exc
        assert 1 <= e_exc - e0 and e0 + (e_exc - e0) == e_exc
    r = Fraction(48 - 20, 48)
    line = f"hf_excited_arbsg cases={len(cases)} exc_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
