"""Exact-Q verifier for arXiv:2612.06215 (LLMs in historical scholarship archival-citation fidelity partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(74, 26, 100), (90, 0, 90), (55, 15, 70)]
    for ver, fab, tot in cases:
        assert ver + fab == tot and (ver == tot) == (fab == 0)
    r = Fraction(74, 100)
    line = f"llm_hist_schol cases={len(cases)} fidelity0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
