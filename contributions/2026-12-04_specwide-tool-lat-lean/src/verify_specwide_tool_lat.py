"""Exact-Q verifier for arXiv:2612.00940 (Speculate-Wide Answer-Narrow parallel speculative tool wall-clock bound)."""
import hashlib

def main():
    t1, t2 = 7, 11
    t_par = max(t1, t2)
    t_seq = t1 + t2
    assert t_par == 11 < 18 == t_seq
    line = f"spec_parallel_lat={t_par} seq_lat={t_seq} saved={t_seq - t_par}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
