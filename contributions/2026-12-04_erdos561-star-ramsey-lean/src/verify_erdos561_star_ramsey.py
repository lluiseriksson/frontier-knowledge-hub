"""Exact-Q verifier for rleshner/erdos-561 (Erdos Problem #561: Size Ramsey numbers of star forests)."""
import hashlib

def size_ramsey_star_forest(ns, ms):
    ns_s = sorted(ns, reverse=True)
    ms_s = sorted(ms, reverse=True)
    s, t = len(ns_s), len(ms_s)
    total = 0
    for k in range(2, s + t + 1):
        best = 0
        for i in range(1, s + 1):
            j = k - i
            if 1 <= j <= t:
                val = ns_s[i - 1] + ms_s[j - 1] - 1
                if val > best:
                    best = val
        total += best
    return total

def main():
    assert size_ramsey_star_forest([5], [7]) == 11
    r22 = size_ramsey_star_forest([5, 2], [6, 3])
    assert r22 == (5 + 6 - 1) + max(5 + 3 - 1, 2 + 6 - 1) + (2 + 3 - 1) == 21
    assert size_ramsey_star_forest([4, 4, 4], [3, 3]) == 24
    line = f"R_hat([5],[7])=11 R_hat([5,2],[6,3])={r22} R_hat(3xK14,2xK13)=24"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
