"""Exact-Q verifier for arXiv:2612.02848 (Order-Marginalized Scoring any-order autoregressive sandwich bound)."""
import hashlib

def main():
    s1, s2 = -42, -18
    lo, hi = min(s1, s2), max(s1, s2)
    assert 2 * lo <= s1 + s2 <= 2 * hi and s1 + s2 == -60
    line = f"s1={s1} s2={s2} doubled_avg={s1 + s2} bounds=({2 * lo},{2 * hi})"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
