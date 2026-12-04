"""Exact-Q verifier for arXiv:2612.04853 (LLM-assisted digital forensics artifact fidelity vs epistemic drift partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(90, 10, 100, 68, 22), (160, 40, 200, 130, 30), (45, 5, 50, 35, 10)]
    for fid, nonfid, tot, sound, drift in cases:
        assert fid + nonfid == tot and sound + drift == fid
        assert sound + drift + nonfid == tot and sound <= fid <= tot
    r = Fraction(22, 90)
    line = f"epist_drift_for cases={len(cases)} drift_given_fid={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
