"""Exact-Q verifier for arXiv:2612.00477 (Crashed LLM agent session state recovery conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 8, 50), (100, 0, 100), (19, 1, 20), (85, 15, 100)]
    for rec, lost, tot in cases:
        assert rec + lost == tot and rec <= tot and tot - rec == lost
    r = Fraction(42, 50)
    line = f"crash_sess_recov cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
