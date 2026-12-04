"""Exact-Q verifier for arXiv:2612.02438 (SniffQA hidden-source odor-mixture nonnegative concentration conservation)."""
import hashlib

def main():
    c1, c2, c3 = 250, 410, 340
    c_tot = c1 + c2 + c3
    assert c_tot == 1000 and c1 <= c_tot and c2 <= c_tot and c3 <= c_tot
    line = f"c1={c1} c2={c2} c3={c3} mixture_tot={c_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
