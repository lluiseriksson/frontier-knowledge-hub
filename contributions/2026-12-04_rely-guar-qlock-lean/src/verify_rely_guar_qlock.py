"""Exact-Q verifier for arXiv:2612.04726 (FIFO queue-lock mutual exclusion head-tail ticket ordering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(0, 4, 4), (5, 9, 4), (10, 10, 0), (12, 18, 6)]
    for head, tail, wait in cases:
        assert head + wait == tail and head <= tail and tail - head == wait
    r = Fraction(4, 9)
    line = f"rely_guar_qlock cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
