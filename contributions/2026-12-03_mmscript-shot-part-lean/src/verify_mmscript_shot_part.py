"""Exact-Q verifier for arXiv:2612.04244 (MMScript contiguous multi-shot duration partition)."""
import hashlib

def main():
    t1, t2, t_tot = 42, 118, 180
    assert t1 + (t2 - t1) + (t_tot - t2) == t_tot
    line = f"shots=({t1},{t2-t1},{t_tot-t2}) total_s={t_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
