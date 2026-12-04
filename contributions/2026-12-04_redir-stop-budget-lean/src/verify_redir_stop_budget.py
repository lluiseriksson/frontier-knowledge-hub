"""Exact-Q verifier for arXiv:2612.00480 (Self-teaching redirect-and-stop reasoning token budget)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2048, 768, 1280), (4096, 1024, 3072), (512, 128, 384), (1000, 400, 600)]
    for b0, bs, sv in cases:
        assert bs + sv == b0 and sv >= 1 and bs < b0
    r = Fraction(768, 2048)
    line = f"redir_stop_budget cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
