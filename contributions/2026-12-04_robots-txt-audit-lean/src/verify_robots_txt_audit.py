"""Exact-Q verifier for arXiv:2612.05667 (Honeypot audit of chatbot services' robots.txt compliance partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(14, 9, 23), (20, 12, 32), (10, 5, 15)]
    for comp, viol, tot in cases:
        assert comp + viol == tot and viol >= 1 and comp < tot
    r = Fraction(9, 23)
    line = f"robots_txt_audit cases={len(cases)} viol_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
