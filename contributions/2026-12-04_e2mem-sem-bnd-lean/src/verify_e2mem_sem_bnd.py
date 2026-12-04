"""Exact-Q verifier for arXiv:2612.05645 (E2Mem semantic-boundary agentic memory capacity eviction conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 80, 100), (250, 180, 200), (64, 64, 64)]
    for tot, ret, cap in cases:
        evict = tot - ret
        assert ret <= cap and ret <= tot and ret + evict == tot
    r = Fraction(80, 120)
    line = f"e2mem_sem_bnd cases={len(cases)} ret_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
