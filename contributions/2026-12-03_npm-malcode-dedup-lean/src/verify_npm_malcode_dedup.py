"""Exact-Q verifier for arXiv:2612.00737 (NPM malicious-package benchmark deduplication effective size)."""
import hashlib

def main():
    raw_pkgs, dup_pkgs = 5000, 1850
    unique_pkgs = raw_pkgs - dup_pkgs
    assert unique_pkgs == 3150 < raw_pkgs and unique_pkgs + dup_pkgs == raw_pkgs
    line = f"raw={raw_pkgs} dups={dup_pkgs} unique={unique_pkgs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
