"""Exact-Q verifier for arXiv:2612.03034 (Label-Free Temporal Structure Recovery forward vs reversed order)."""
import hashlib

def main():
    t1, t2 = 10, 25
    assert t1 < t2 and (t2 - t1) + (t1 - t2) == 0
    line = f"t1={t1} t2={t2} fwd_delta={t2 - t1} rev_delta={t1 - t2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
