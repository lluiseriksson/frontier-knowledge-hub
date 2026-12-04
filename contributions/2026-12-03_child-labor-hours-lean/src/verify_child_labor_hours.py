"""Exact-Q verifier for arXiv:2612.01384 (Child labor total weekly hours including household chores)."""
import hashlib

def main():
    threshold = 28
    # Children (econ_hrs, chore_hrs)
    pop = [(30, 5), (20, 12), (10, 8), (25, 6), (40, 10)]
    econ_only = sum(1 for e, _ in pop if e >= threshold)
    total_inc = sum(1 for e, c in pop if e + c >= threshold)
    assert econ_only == 2 and total_inc == 4 and total_inc >= econ_only
    line = f"threshold={threshold} econ_only={econ_only} total_inc={total_inc}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
