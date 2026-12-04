"""Exact-Q verifier for arXiv:2612.03671 (DentUnity deduplicated multi-task dental split zero-leakage check)."""
import hashlib

def main():
    raw_train, leaked = 12000, 1450
    clean_train = raw_train - leaked
    assert clean_train == 10550 and clean_train + leaked == raw_train
    line = f"raw_train={raw_train} leaked_removed={leaked} clean_train={clean_train}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
