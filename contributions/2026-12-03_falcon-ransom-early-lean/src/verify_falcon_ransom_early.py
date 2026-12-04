"""Exact-Q verifier for arXiv:2612.01011 (Falcon lifecycle-aware early ransomware detection savings)."""
import hashlib

def main():
    rate, t_early, t_late = 45, 2, 15  # files/sec, seconds
    enc_early = rate * t_early
    enc_late = rate * t_late
    saved = enc_late - enc_early
    assert saved == rate * (t_late - t_early) == 585
    line = f"enc_early={enc_early} enc_late={enc_late} files_saved={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
