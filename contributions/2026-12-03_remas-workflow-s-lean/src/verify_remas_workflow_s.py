"""Exact-Q verifier for arXiv:2612.03298 (ReMAS compact-workflow first-stage search token savings)."""
import hashlib

def main():
    candidates, c_full, c_compact = 100, 4000, 800
    saved = candidates * (c_full - c_compact)
    assert candidates * c_full - candidates * c_compact == saved == 320000
    line = f"candidates={candidates} full={c_full} compact={c_compact} saved_tok={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
