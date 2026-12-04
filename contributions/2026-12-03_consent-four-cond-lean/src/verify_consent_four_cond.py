"""Exact-Q verifier for arXiv:2612.03868 (Four-condition contextual-integrity consent validity)."""
import hashlib

def valid_consent(inf: bool, free: bool, spec: bool, rev: bool) -> bool:
    return inf and free and spec and rev

def main():
    valid_cnt = 0
    for a in (False, True):
        for b in (False, True):
            for c in (False, True):
                for d in (False, True):
                    if valid_consent(a, b, c, d):
                        assert a and b and c and d
                        valid_cnt += 1
    assert valid_cnt == 1
    line = f"states=16 valid={valid_cnt} invalid={16 - valid_cnt}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
