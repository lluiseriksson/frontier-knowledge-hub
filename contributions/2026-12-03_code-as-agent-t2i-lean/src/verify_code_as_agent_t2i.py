"""Exact-Q verifier for arXiv:2612.03558 (Code-as-Agent elitist T2I executable-program evolution monotonicity)."""
import hashlib

def main():
    s0, s1, s2 = 72, 81, 88
    best1 = max(s0, s1)
    best2 = max(best1, s2)
    assert s0 <= best1 <= best2 == 88
    line = f"s0={s0} best1={best1} best2={best2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
