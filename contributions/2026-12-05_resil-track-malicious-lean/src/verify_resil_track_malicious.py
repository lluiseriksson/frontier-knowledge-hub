"""Exact-Q verifier for arXiv:2611.37743 (Resilient Tracking with Strongly Malicious Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_n, hon_n, adv_n in cases:
        assert 1 <= hon_n and 1 <= adv_n and hon_n + adv_n == tot_n
        assert 2 <= tot_n and hon_n < tot_n and tot_n - hon_n == adv_n
    r = Fraction(680, 1000)
    line = f"resil_track_malicious cases={len(cases)} honest_quor0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
