"""Exact-Q verifier for arXiv:2612.00121 (AI personhood necessary-condition modus tollens falsification table)."""
import hashlib

def main():
    # For every truth assignment where (P -> Q) and (not Q) hold, P must be False
    valid_p = [P for P in (False, True) for Q in (False, True) if ((not P) or Q) and (not Q)]
    assert valid_p == [False]
    line = f"valid_personhood_assignments={len(valid_p)} must_be_false={valid_p[0]}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
