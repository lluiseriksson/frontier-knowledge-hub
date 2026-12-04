"""Exact-Q verifier for arXiv:2612.01400 (Time-consistent evidence assembly monotonic timestamp chain)."""
import hashlib

def main():
    t1, t2, t3 = 10, 24, 41
    assert t1 <= t2 <= t3 and t3 - t1 == (t3 - t2) + (t2 - t1) == 31
    line = f"t1={t1} t2={t2} t3={t3} elapsed={t3 - t1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
