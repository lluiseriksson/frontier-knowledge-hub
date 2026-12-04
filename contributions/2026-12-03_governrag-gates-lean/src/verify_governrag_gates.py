"""Exact-Q verifier for arXiv:2612.02208 (GovernRAG conjunctive governance gates)."""
import hashlib

def allow(acc: bool, ver: bool, grd: bool, conf: bool) -> bool:
    return acc and ver and grd and conf

def main():
    passed = 0
    for a in (False, True):
        for v in (False, True):
            for g in (False, True):
                for c in (False, True):
                    res = allow(a, v, g, c)
                    if res:
                        assert a and v and g and c
                        passed += 1
                    else:
                        assert not (a and v and g and c)
    assert passed == 1
    line = f"truth_table_rows=16 allowed={passed} abstained={16 - passed}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
